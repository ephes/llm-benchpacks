"""Reporter: assemble adapter + collector + reporter contributions.

Per ``docs/architecture.md`` "Result Record Envelope" the reporter is
responsible for ``pack``/``case``/``timing.total_tps``/``scoring`` and writes
the combined record to ``run.jsonl``.  Verifiers run *before* the JSONL line
is appended so that the ``scoring`` field is present in the same record.
"""

from __future__ import annotations

import json
import math
import os
import re
import stat
from contextlib import contextmanager
from pathlib import Path
from typing import Any

from .adapters import AdapterResult
from .compare import markdown_cell, markdown_code, markdown_text
from .external_agent_model_calls import ModelCallLogError, summarize_model_call_logs
from .packs import Case, Pack
from .repo_task_outcomes import (
    count_repo_task_outcomes,
    format_patch_bytes,
    format_repetition,
    format_verify_exit_code,
    summarize_repo_task_outcomes,
)
from .run_metadata import validate_run_metadata
from .scoring import evaluate
from .safe_files import admitted_directory, atomic_write_at, trusted_root


def _relativize(path: str, base: Path) -> str:
    candidate = Path(path)
    try:
        return str(candidate.resolve().relative_to(base.resolve()))
    except (OSError, ValueError):
        return str(candidate)


def _optional_telemetry(value: Any) -> Any:
    return None if isinstance(value, float) and not math.isfinite(value) else value


def _total_tps(tokens_out: int | None, wall_s: float | None) -> float | None:
    if not tokens_out or not wall_s:
        return None
    tps = tokens_out / wall_s
    return round(tps, 4) if math.isfinite(tps) else None


class ResultEncodingError(ValueError):
    """Measured result evidence cannot be encoded as strict JSON."""


def encode_hardware(hardware: dict[str, Any]) -> bytes:
    """Encode hardware evidence as strict JSON bytes for ``hardware.json``."""
    try:
        return (json.dumps(hardware, indent=2, allow_nan=False) + "\n").encode("utf-8")
    except ValueError as exc:
        raise ResultEncodingError("could not encode hardware.json as strict JSON") from exc


class RunReporter:
    """Coordinates raw paths, scoring, ``run.jsonl``, ``hardware.json`` and ``summary.md``."""

    def __init__(self, output_dir: Path, pack: Pack) -> None:
        self.output_dir = Path(output_dir)
        self.pack = pack
        self.raw_dir = self.output_dir / "raw"
        self.raw_dir.mkdir(parents=True, exist_ok=True)
        self.records: list[dict[str, Any]] = []
        self._jsonl_uncertain = False
        self._jsonl_path = self.output_dir / "run.jsonl"
        self._synced_jsonl_identity: tuple[int, int] | None = None
        self._trusted_output = trusted_root(self.output_dir)
        with admitted_directory(self._trusted_output) as directory:
            opened = os.fstat(directory)
            self._directory_identity = (opened.st_dev, opened.st_ino)

    @contextmanager
    def _directory(self):
        with admitted_directory(self._trusted_output) as directory:
            opened = os.fstat(directory)
            if (opened.st_dev, opened.st_ino) != self._directory_identity:
                raise OSError("reporter output directory was exchanged")
            yield directory

    @contextmanager
    def _open_stream(self, directory: int):
        flags = os.O_RDWR | os.O_NOFOLLOW | os.O_NONBLOCK
        if self._synced_jsonl_identity is None:
            flags |= os.O_CREAT
        fd = os.open(self._jsonl_path.name, flags, 0o666, dir_fd=directory)
        try:
            opened = os.fstat(fd)
            if not stat.S_ISREG(opened.st_mode) or opened.st_nlink != 1:
                raise OSError("reporter artifact must be a single-link regular file")
            identity = (opened.st_dev, opened.st_ino)
            if self._synced_jsonl_identity is not None and identity != self._synced_jsonl_identity:
                raise OSError("run.jsonl was exchanged; start a fresh reporter/output")
            yield fd, opened
        finally:
            os.close(fd)

    def _require_stream_name(self, directory: int, identity: tuple[int, int]) -> None:
        current = os.stat(self._jsonl_path.name, dir_fd=directory, follow_symlinks=False)
        if (current.st_dev, current.st_ino) != identity:
            raise OSError("run.jsonl was exchanged; start a fresh reporter/output")
        if not stat.S_ISREG(current.st_mode) or current.st_nlink != 1:
            raise OSError("run.jsonl must be a single-link regular file")

    def case_paths(self, case: Case) -> tuple[Path, Path]:
        return (
            self.raw_dir / f"{case.id}.request.json",
            self.raw_dir / f"{case.id}.response.json",
        )

    def measured_paths(
        self,
        case: Case,
        repetition: int,
        total_repetitions: int,
    ) -> tuple[Path, Path]:
        if isinstance(repetition, bool) or not isinstance(repetition, int):
            raise ValueError("repetition must be an integer >= 1")
        if repetition < 1:
            raise ValueError("repetition must be an integer >= 1")
        if isinstance(total_repetitions, bool) or not isinstance(total_repetitions, int):
            raise ValueError("total_repetitions must be an integer >= 1")
        if total_repetitions < 1:
            raise ValueError("total_repetitions must be an integer >= 1")
        if repetition > total_repetitions:
            raise ValueError("repetition must be <= total_repetitions")
        if total_repetitions == 1:
            return self.case_paths(case)
        prefix = f"{case.id}.rep-{repetition:03d}"
        return (
            self.raw_dir / f"{prefix}.request.json",
            self.raw_dir / f"{prefix}.response.json",
        )

    def warmup_paths(self, case: Case, warmup_index: int) -> tuple[Path, Path]:
        if isinstance(warmup_index, bool) or not isinstance(warmup_index, int):
            raise ValueError("warmup_index must be an integer >= 1")
        if warmup_index < 1:
            raise ValueError("warmup_index must be an integer >= 1")
        prefix = f"{case.id}.warmup-{warmup_index:03d}"
        return (
            self.raw_dir / f"{prefix}.request.json",
            self.raw_dir / f"{prefix}.response.json",
        )

    def record(
        self,
        case: Case,
        adapter_result: AdapterResult,
        sample: dict[str, Any],
        repetition: int | None = None,
        *,
        workspace: dict[str, Any] | None = None,
        patch: dict[str, Any] | None = None,
        task: dict[str, Any] | None = None,
        verify: dict[str, Any] | None = None,
        repo_task: dict[str, Any] | None = None,
        scoring_override: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        self._require_certain_stream()
        scoring_cfg = case.scoring or self.pack.scoring
        scoring_result = (
            dict(scoring_override)
            if scoring_override is not None
            else evaluate(scoring_cfg, adapter_result.output_text)
        )

        timing = {
            key: value if key == "wall_s" else _optional_telemetry(value)
            for key, value in adapter_result.timing.to_dict().items()
        }
        tokens = {
            key: _optional_telemetry(value)
            for key, value in adapter_result.tokens.to_dict().items()
        }
        timing["total_tps"] = _total_tps(
            tokens["output"], timing["wall_s"],
        )

        record: dict[str, Any] = {
            "pack": {"id": self.pack.id, "version": self.pack.version},
            "case": case.id,
            "adapter": adapter_result.adapter,
            "endpoint": adapter_result.endpoint,
            "model": adapter_result.model,
            "ok": adapter_result.ok,
            "timing": timing,
            "tokens": tokens,
            "resources": {
                "memory_mb": _optional_telemetry(sample.get("memory_mb")),
                "gpu_memory_mb": _optional_telemetry(sample.get("gpu_memory_mb")),
            },
            "scoring": scoring_result,
            "raw": {
                "request_path": _relativize(
                    adapter_result.raw.request_path, self.output_dir
                ),
                "response_path": _relativize(
                    adapter_result.raw.response_path, self.output_dir
                ),
            },
        }
        if repetition is not None:
            if isinstance(repetition, bool) or not isinstance(repetition, int):
                raise ValueError("repetition must be an integer >= 1")
            if repetition < 1:
                raise ValueError("repetition must be an integer >= 1")
            record["repetition"] = repetition
        if workspace is not None:
            record["workspace"] = dict(workspace)
        if patch is not None:
            record["patch"] = dict(patch)
        if task is not None:
            record["task"] = dict(task)
        if verify is not None:
            record["verify"] = dict(verify)
        if repo_task is not None:
            record["repo_task"] = dict(repo_task)
        if adapter_result.backend is not None:
            record["backend"] = adapter_result.backend
        if adapter_result.error is not None:
            record["error"] = adapter_result.error

        try:
            payload = (json.dumps(record, allow_nan=False) + "\n").encode("utf-8")
        except ValueError as exc:
            raise ResultEncodingError("could not encode run.jsonl record as strict JSON") from exc
        # This reporter exclusively owns the file; no concurrent appenders.
        # Unbuffered writes make rollback independent of pending text buffers.
        appended = False
        durable = False
        synced = False
        try:
            with self._directory() as directory, self._open_stream(directory) as (fd, opened):
                previous_length = opened.st_size
                identity = (opened.st_dev, opened.st_ino)
                try:
                    with os.fdopen(fd, "a+b", buffering=0, closefd=False) as fh:
                        fh.seek(0, 2)
                        if fh.write(payload) != len(payload):
                            raise OSError("Incomplete run.jsonl append")
                except BaseException as exc:
                    try:
                        os.ftruncate(fd, previous_length)
                        os.fsync(fd)
                    except BaseException:
                        self._jsonl_uncertain = True
                        exc.add_note("run.jsonl rollback failed; stream uncertain; "
                                     "further appends and summaries refused")
                    raise
                appended = True
                os.fsync(fd)
                if previous_length == 0 or self._synced_jsonl_identity is None:
                    os.fsync(directory)
                durable = True
                self._require_stream_name(directory, identity)
                synced = True
        except BaseException as exc:
            if appended:
                self._jsonl_uncertain = True
                if synced:
                    reason = "append cleanup failed; stream uncertain"
                elif durable:
                    reason = "append landed in an exchanged stream"
                else:
                    reason = "append visible; durability uncertain"
                exc.add_note(f"run.jsonl {reason}; "
                             "further appends and summaries refused")
            raise
        self._synced_jsonl_identity = identity
        self.records.append(record)
        return record

    def write_hardware(self, hardware: dict[str, Any]) -> None:
        data = encode_hardware(hardware)
        with self._directory() as directory:
            atomic_write_at(directory, "hardware.json", data)

    def write_run_metadata(self, metadata: dict[str, Any]) -> None:
        data = (json.dumps(validate_run_metadata(metadata), indent=2,
                           sort_keys=True, allow_nan=False) + "\n").encode("utf-8")
        with self._directory() as directory:
            atomic_write_at(directory, "run-metadata.json", data)

    def write_summary(
        self,
        hardware: dict[str, Any],
        run_metadata: dict[str, Any] | None = None,
    ) -> None:
        self._require_certain_stream()
        lines: list[str] = []
        lines.append(f"# {self.pack.id} ({self.pack.version})")
        lines.append("")
        if self.pack.description:
            lines.append(self.pack.description)
            lines.append("")
        lines.append(
            f"Host: {markdown_code(hardware.get('hostname', 'unknown'))} "
            f"({markdown_text(hardware.get('platform', 'unknown'))})"
        )
        if hardware.get("cpu_model"):
            lines.append(f"CPU: {markdown_text(hardware['cpu_model'])}")
        if hardware.get("ram_mb"):
            lines.append(f"RAM: {markdown_text(hardware['ram_mb'])} MB")
        gpus = hardware.get("gpus") or []
        if gpus:
            parts = []
            for g in gpus:
                model = markdown_text(g.get("model", "?"))
                vram = g.get("vram_mb")
                parts.append(f"{model} ({markdown_text(vram)} MB)" if vram else model)
            lines.append("GPU: " + ", ".join(parts))
        if run_metadata is not None:
            lines.append("")
            lines.append("## Runtime Metadata")
            lines.append("")
            for label, section in (
                ("Runtime", "runtime"),
                ("Model", "model"),
                ("Operating conditions", "operating_conditions"),
            ):
                value = run_metadata.get(section)
                if isinstance(value, dict):
                    lines.append(f"{label}: {markdown_text(_compact_summary_mapping(value))}")
            notes = run_metadata.get("notes")
            if isinstance(notes, str) and notes.strip():
                notes = "\n".join(notes.splitlines()).strip()
                paragraphs = re.split(r"\n(?:[^\S\n]*\n)+", notes)
                lines.append("Notes: " + "\n\n".join(map(markdown_text, paragraphs)))
        try:
            model_call_summaries = summarize_model_call_logs(self.output_dir)
        except ModelCallLogError as exc:
            lines.append("")
            lines.append("## External-Agent Model Calls")
            lines.append("")
            lines.append(f"Could not summarize model-call logs: {exc}")
        else:
            if model_call_summaries:
                lines.append("")
                lines.append("## External-Agent Model Calls")
                lines.append("")
                lines.append(
                    "| case | repetition | calls | valid | invalid | ok | failed | "
                    "errors | models | adapters | endpoints | duration_s | "
                    "prompt_tokens | output_tokens | cached_prompt_tokens | "
                    "response_formats | token_budget_fields | finish_reasons |"
                )
                lines.append(
                    "|------|------------|-------|-------|---------|----|--------|"
                    "--------|--------|----------|-----------|------------|"
                    "---------------|---------------|----------------------|"
                    "------------------|---------------------|----------------|"
                )
                for summary in model_call_summaries:
                    lines.append(_model_call_summary_row(summary))
        repo_task_outcomes = summarize_repo_task_outcomes(
            self.records,
            self.output_dir,
        )
        if repo_task_outcomes:
            lines.append("")
            lines.append("## Repo-Task Outcome Summary")
            lines.append("")
            lines.append(
                "| rows | passed | failed-no-mutation | failed-source-mutation | "
                "failed-non-source-mutation | failed-unknown-mutation | other |"
            )
            lines.append(
                "|------|--------|--------------------|------------------------|"
                "----------------------------|-------------------------|-------|"
            )
            counts = count_repo_task_outcomes(repo_task_outcomes)
            lines.append(
                "| {total} | {passed} | {failed_no_mutation} | "
                "{failed_source_mutation} | {failed_non_source_mutation} | "
                "{failed_unknown_mutation} | "
                "{other} |".format(
                    total=counts.total,
                    passed=counts.passed,
                    failed_no_mutation=counts.failed_no_mutation,
                    failed_source_mutation=counts.failed_source_mutation,
                    failed_non_source_mutation=counts.failed_non_source_mutation,
                    failed_unknown_mutation=counts.failed_unknown_mutation,
                    other=counts.other,
                )
            )
            lines.append("")
            lines.append("## Repo-Task Outcomes")
            lines.append("")
            lines.append(
                "| case | repetition | repo_task | verify_exit | scoring | "
                "patch_bytes | outcome |"
            )
            lines.append(
                "|------|------------|-----------|-------------|---------|"
                "-------------|---------|"
            )
            for outcome in repo_task_outcomes:
                lines.append(_repo_task_outcome_row(outcome))
        lines.append("")
        lines.append("| case | adapter | model | ok | wall_s | total_tps | scoring |")
        lines.append("|------|---------|-------|----|--------|-----------|---------|")
        for record in self.records:
            case_label = record["case"]
            if "repetition" in record:
                case_label = f"{case_label}#{record['repetition']}"
            scoring = record.get("scoring")
            scoring_cell = (
                "—"
                if scoring is None
                else f"{scoring['mode']}: {'pass' if scoring['passed'] else 'fail'}"
            )
            lines.append(
                "| {case} | {adapter} | {model} | {ok} | {wall:.3f} | {tps} | {sc} |".format(
                    case=_summary_table_cell(str(case_label)),
                    adapter=_summary_table_cell(str(record["adapter"])),
                    model=_summary_table_cell(str(record["model"])),
                    ok="yes" if record["ok"] else "no",
                    wall=record["timing"]["wall_s"],
                    tps=(
                        f"{record['timing']['total_tps']:.2f}"
                        if record["timing"]["total_tps"] is not None
                        else "—"
                    ),
                    sc=scoring_cell,
                )
            )
        lines.append("")
        data = "\n".join(lines).encode("utf-8")
        with self._directory() as directory:
            if self._synced_jsonl_identity is not None:
                self._require_stream_name(directory, self._synced_jsonl_identity)
            atomic_write_at(directory, "summary.md", data)

    def _require_certain_stream(self) -> None:
        if self._jsonl_uncertain:
            raise OSError("run.jsonl stream uncertain; "
                          "inspect the artifact and start a fresh reporter/output")


def _compact_summary_mapping(values: dict[str, Any]) -> str:
    if not values:
        return "—"
    return "; ".join(
        f"{key}={_compact_summary_value(value)}"
        for key, value in sorted(values.items())
        if value not in (None, "", [])
    ) or "—"


def _compact_summary_value(value: Any) -> str:
    if isinstance(value, dict):
        return json.dumps(value, sort_keys=True)
    if isinstance(value, list):
        return json.dumps(value)
    return str(value)


def _model_call_summary_row(summary: Any) -> str:
    return (
        "| {case} | {repetition} | {calls} | {valid} | {invalid} | {ok} | "
        "{failed} | {errors} | {models} | {adapters} | {endpoints} | "
        "{duration} | {prompt} | {output} | {cached} | {response_formats} | "
        "{token_budget_fields} | {finish_reasons} |"
    ).format(
        case=_summary_table_cell(summary.case),
        repetition=summary.repetition,
        calls=summary.calls,
        valid=summary.valid,
        invalid=summary.invalid,
        ok=summary.ok,
        failed=summary.failed,
        errors=summary.error_count,
        models=_summary_table_cell(_compact_summary_list(summary.models)),
        adapters=_summary_table_cell(_compact_summary_list(summary.adapters)),
        endpoints=_summary_table_cell(_compact_summary_list(summary.endpoints)),
        duration=(
            f"{summary.duration_s:.6f}" if summary.duration_s is not None else "—"
        ),
        prompt=summary.prompt_tokens if summary.prompt_tokens is not None else "—",
        output=summary.output_tokens if summary.output_tokens is not None else "—",
        cached=(
            summary.cached_prompt_tokens
            if summary.cached_prompt_tokens is not None
            else "—"
        ),
        response_formats=_summary_table_cell(
            _compact_summary_list(summary.response_formats)
        ),
        token_budget_fields=_summary_table_cell(
            _compact_summary_list(summary.token_budget_fields)
        ),
        finish_reasons=_summary_table_cell(
            _compact_summary_list(summary.finish_reasons)
        ),
    )


def _repo_task_outcome_row(outcome: Any) -> str:
    return (
        "| {case} | {repetition} | {repo_status} | {verify_exit} | {scoring} | "
        "{patch_bytes} | {result} |"
    ).format(
        case=_summary_table_cell(outcome.case),
        repetition=format_repetition(outcome.repetition),
        repo_status=_summary_table_cell(outcome.repo_status),
        verify_exit=format_verify_exit_code(outcome.verify_exit_code),
        scoring=_summary_table_cell(outcome.scoring),
        patch_bytes=format_patch_bytes(outcome.patch_bytes),
        result=_summary_table_cell(outcome.outcome),
    )


def _compact_summary_list(values: tuple[str, ...]) -> str:
    return ", ".join(values) if values else "—"


def _summary_table_cell(value: str) -> str:
    return markdown_cell(value)
