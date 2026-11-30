"""Tests for benchpack.results (the reporter)."""

from __future__ import annotations

import json
import os
import stat
from pathlib import Path
from unittest.mock import patch

import pytest

from benchpack import run_metadata
from benchpack.adapters import AdapterResult, RawPaths, Timing, Tokens
from benchpack.packs import Case, Pack, Scoring
from benchpack.results import ResultEncodingError, RunReporter


def make_pack(tmp_path: Path, scoring: Scoring | None = None) -> Pack:
    return Pack(
        id="smoke-chat",
        version="0.1.0",
        description="test",
        defaults={},
        cases=[
            Case(
                id="capital",
                kind="chat",
                prompt="What is the capital of France?",
                scoring=None,
                raw={},
            )
        ],
        scoring=scoring,
        path=tmp_path / "pack",
    )


def make_adapter_result(out_dir: Path, output_text: str = "Paris.") -> AdapterResult:
    raw_dir = out_dir / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)
    req = raw_dir / "capital.request.json"
    resp = raw_dir / "capital.response.json"
    req.write_text("{}")
    resp.write_text("{}")
    return AdapterResult(
        adapter="ollama-generate",
        endpoint="http://localhost:11434/api/generate",
        model="qwen3-coder",
        ok=True,
        timing=Timing(wall_s=4.0, ttft_s=0.5, prefill_tps=950.0, decode_tps=42.0),
        tokens=Tokens(prompt=32768, output=192),
        raw=RawPaths(request_path=str(req), response_path=str(resp)),
        output_text=output_text,
        backend={"prompt_eval_count": 32768},
    )


def make_adapter_result_for_paths(
    request_path: Path,
    response_path: Path,
    output_text: str = "Paris.",
) -> AdapterResult:
    request_path.write_text("{}")
    response_path.write_text("{}")
    return AdapterResult(
        adapter="ollama-generate",
        endpoint="http://localhost:11434/api/generate",
        model="qwen3-coder",
        ok=True,
        timing=Timing(wall_s=4.0),
        tokens=Tokens(prompt=7, output=2),
        raw=RawPaths(
            request_path=str(request_path),
            response_path=str(response_path),
        ),
        output_text=output_text,
    )


def test_record_matches_documented_combined_shape(tmp_path: Path) -> None:
    out = tmp_path / "run"
    pack = make_pack(tmp_path, scoring=Scoring(mode="contains", expected="Paris"))
    reporter = RunReporter(out, pack)
    ar = make_adapter_result(out)

    record = reporter.record(
        pack.cases[0],
        ar,
        sample={"memory_mb": 6234, "gpu_memory_mb": 14820},
    )

    # All fields from docs/architecture.md "Combined record" must be present.
    assert record["pack"] == {"id": "smoke-chat", "version": "0.1.0"}
    assert record["case"] == "capital"
    assert record["adapter"] == "ollama-generate"
    assert record["endpoint"] == "http://localhost:11434/api/generate"
    assert record["model"] == "qwen3-coder"
    assert record["ok"] is True

    timing = record["timing"]
    assert timing["wall_s"] == 4.0
    assert timing["ttft_s"] == 0.5
    assert timing["prefill_tps"] == 950.0
    assert timing["decode_tps"] == 42.0
    assert timing["total_tps"] == 48.0  # 192 / 4.0

    assert record["tokens"] == {
        "prompt": 32768,
        "output": 192,
        "cached_prompt": None,
    }
    assert record["resources"] == {"memory_mb": 6234, "gpu_memory_mb": 14820}
    assert record["scoring"] == {"mode": "contains", "passed": True}

    # raw paths are relative to the run dir per the spec example.
    assert record["raw"]["request_path"] == "raw/capital.request.json"
    assert record["raw"]["response_path"] == "raw/capital.response.json"

    # backend table from the adapter is preserved verbatim.
    assert record["backend"] == {"prompt_eval_count": 32768}


def test_record_appends_to_run_jsonl(tmp_path: Path) -> None:
    out = tmp_path / "run"
    pack = make_pack(tmp_path)
    reporter = RunReporter(out, pack)
    reporter.record(
        pack.cases[0],
        make_adapter_result(out),
        sample={"memory_mb": None, "gpu_memory_mb": None},
    )

    lines = (out / "run.jsonl").read_text().strip().splitlines()
    assert len(lines) == 1
    record = json.loads(lines[0])
    assert record["case"] == "capital"
    assert record["tokens"]["cached_prompt"] is None


def _reject_nonfinite_json(constant: str) -> None:
    pytest.fail(f"Nonfinite JSON constant: {constant}")


@pytest.mark.parametrize(
    ("wall_s", "output"), [(4.0, None), (1e-308, 192)],
    ids=["nonfinite-tokens", "overflowing-rate"],
)
def test_record_normalizes_nonfinite_optional_telemetry(
    tmp_path: Path, wall_s: float, output: int | None,
) -> None:
    out = tmp_path / "run"
    pack = make_pack(tmp_path)
    reporter = RunReporter(out, pack)
    adapter_result = make_adapter_result(out)
    adapter_result.timing = Timing(
        wall_s=wall_s, ttft_s=float("nan"), prefill_tps=float("inf"), decode_tps=42.0,
    )
    if output is None:
        # An adapter can supply runtime values outside the annotated schema.
        adapter_result.tokens.output = float("-inf")  # type: ignore[assignment]

    record = reporter.record(
        pack.cases[0], adapter_result,
        sample={"memory_mb": float("-inf"), "gpu_memory_mb": 14820},
    )

    assert json.loads(
        (out / "run.jsonl").read_text(), parse_constant=_reject_nonfinite_json,
    ) == record
    assert record["timing"] == {
        "wall_s": wall_s, "ttft_s": None, "prefill_tps": None, "decode_tps": 42.0,
        "total_tps": None,
    }
    assert record["tokens"] == {"prompt": 32768, "output": output, "cached_prompt": None}
    assert record["resources"] == {"memory_mb": None, "gpu_memory_mb": 14820}


@pytest.mark.parametrize("field", ["scoring", "wall_s"])
def test_record_rejects_nonfinite_row_before_append(tmp_path: Path, field: str) -> None:
    out = tmp_path / "run"
    pack = make_pack(tmp_path)
    reporter = RunReporter(out, pack)
    case = pack.cases[0]
    adapter_result = make_adapter_result(out)
    first = reporter.record(case, adapter_result, sample={})
    run_jsonl = out / "run.jsonl"
    original = run_jsonl.read_bytes()

    scoring = None
    if field == "scoring":
        scoring = {"mode": "verify-script", "passed": True, "metrics": {"extra": float("nan")}}
    else:
        adapter_result.timing.wall_s = float("inf")
    with pytest.raises(ValueError, match=r"run\.jsonl"):
        reporter.record(case, adapter_result, sample={}, scoring_override=scoring)

    assert run_jsonl.read_bytes() == original
    assert reporter.records == [first]
    reporter.record(case, make_adapter_result(out), sample={})
    assert [
        json.loads(line, parse_constant=_reject_nonfinite_json)
        for line in run_jsonl.read_text().splitlines()
    ] == [first, first]


def test_record_writes_cached_prompt_tokens_to_run_jsonl(tmp_path: Path) -> None:
    out = tmp_path / "run"
    pack = make_pack(tmp_path)
    reporter = RunReporter(out, pack)
    adapter_result = make_adapter_result(out)
    adapter_result.tokens = Tokens(prompt=104, output=32, cached_prompt=103)

    reporter.record(
        pack.cases[0],
        adapter_result,
        sample={"memory_mb": None, "gpu_memory_mb": None},
    )

    record = json.loads((out / "run.jsonl").read_text())
    assert record["tokens"] == {
        "prompt": 104,
        "output": 32,
        "cached_prompt": 103,
    }


def test_record_uses_per_case_scoring_override(tmp_path: Path) -> None:
    out = tmp_path / "run"
    pack = Pack(
        id="mix",
        version="0.1.0",
        description="",
        defaults={},
        cases=[
            Case(
                id="capital",
                kind="chat",
                prompt="x",
                scoring=Scoring(mode="contains", expected="London"),
                raw={},
            )
        ],
        scoring=Scoring(mode="contains", expected="Paris"),
        path=tmp_path / "pack",
    )
    reporter = RunReporter(out, pack)
    record = reporter.record(
        pack.cases[0],
        make_adapter_result(out, output_text="Paris."),
        sample={"memory_mb": None, "gpu_memory_mb": None},
    )
    # Per-case override wins; "London" not in "Paris." → passed False.
    assert record["scoring"] == {"mode": "contains", "passed": False}


def test_record_scoring_null_when_pack_has_none(tmp_path: Path) -> None:
    out = tmp_path / "run"
    pack = make_pack(tmp_path)  # no scoring at all
    reporter = RunReporter(out, pack)
    record = reporter.record(
        pack.cases[0],
        make_adapter_result(out),
        sample={"memory_mb": None, "gpu_memory_mb": None},
    )
    assert record["scoring"] is None


def test_record_can_include_verifier_fields_and_scoring_override(
    tmp_path: Path,
) -> None:
    out = tmp_path / "run"
    pack = make_pack(
        tmp_path,
        scoring=Scoring(mode="verify-script", script="verify/check.py"),
    )
    reporter = RunReporter(out, pack)

    record = reporter.record(
        pack.cases[0],
        make_adapter_result(out, output_text="not prompt-scored"),
        sample={"memory_mb": None, "gpu_memory_mb": None},
        verify={
            "path": "verify/capital/rep-001.json",
            "stdout_path": "verify/capital/rep-001.stdout.log",
            "stderr_path": "verify/capital/rep-001.stderr.log",
        },
        repo_task={"status": "passed", "verify_exit_code": 0},
        scoring_override={"mode": "verify-script", "passed": True},
    )

    assert record["verify"] == {
        "path": "verify/capital/rep-001.json",
        "stdout_path": "verify/capital/rep-001.stdout.log",
        "stderr_path": "verify/capital/rep-001.stderr.log",
    }
    assert record["repo_task"] == {"status": "passed", "verify_exit_code": 0}
    assert record["scoring"] == {"mode": "verify-script", "passed": True}


def test_total_tps_null_when_inputs_missing(tmp_path: Path) -> None:
    out = tmp_path / "run"
    pack = make_pack(tmp_path)
    reporter = RunReporter(out, pack)
    raw_dir = out / "raw"  # already created by reporter
    req = raw_dir / "capital.request.json"
    resp = raw_dir / "capital.response.json"
    req.write_text("{}")
    resp.write_text("{}")
    ar = AdapterResult(
        adapter="openai-chat",
        endpoint="http://example.test/v1/chat/completions",
        model="m",
        ok=True,
        timing=Timing(wall_s=2.0),
        tokens=Tokens(prompt=None, output=None),
        raw=RawPaths(request_path=str(req), response_path=str(resp)),
        output_text="",
    )
    record = reporter.record(
        pack.cases[0],
        ar,
        sample={"memory_mb": None, "gpu_memory_mb": None},
    )
    assert record["timing"]["total_tps"] is None


def test_case_paths_inside_raw_subdir(tmp_path: Path) -> None:
    out = tmp_path / "run"
    pack = make_pack(tmp_path)
    reporter = RunReporter(out, pack)
    req, resp = reporter.case_paths(pack.cases[0])
    assert req == out / "raw" / "capital.request.json"
    assert resp == out / "raw" / "capital.response.json"
    assert req.parent.exists()


def test_repetition_and_warmup_paths_use_stable_suffixes(tmp_path: Path) -> None:
    out = tmp_path / "run"
    pack = make_pack(tmp_path)
    reporter = RunReporter(out, pack)

    req, resp = reporter.measured_paths(pack.cases[0], 1, 1)
    assert req == out / "raw" / "capital.request.json"
    assert resp == out / "raw" / "capital.response.json"

    req, resp = reporter.measured_paths(pack.cases[0], 2, 3)
    assert req == out / "raw" / "capital.rep-002.request.json"
    assert resp == out / "raw" / "capital.rep-002.response.json"

    req, resp = reporter.warmup_paths(pack.cases[0], 1)
    assert req == out / "raw" / "capital.warmup-001.request.json"
    assert resp == out / "raw" / "capital.warmup-001.response.json"


@pytest.mark.parametrize("repetition", [0, -1, True, "1"])
def test_measured_paths_rejects_invalid_repetition(
    tmp_path: Path,
    repetition: object,
) -> None:
    out = tmp_path / "run"
    pack = make_pack(tmp_path)
    reporter = RunReporter(out, pack)

    with pytest.raises(ValueError, match="repetition"):
        reporter.measured_paths(
            pack.cases[0],
            repetition,  # type: ignore[arg-type]
            1,
        )


@pytest.mark.parametrize("total_repetitions", [0, -1, True, "1"])
def test_measured_paths_rejects_invalid_total_repetitions(
    tmp_path: Path,
    total_repetitions: object,
) -> None:
    out = tmp_path / "run"
    pack = make_pack(tmp_path)
    reporter = RunReporter(out, pack)

    with pytest.raises(ValueError, match="total_repetitions"):
        reporter.measured_paths(
            pack.cases[0],
            1,
            total_repetitions,  # type: ignore[arg-type]
        )


@pytest.mark.parametrize("warmup_index", [0, -1, True, "1"])
def test_warmup_paths_rejects_invalid_warmup_index(
    tmp_path: Path,
    warmup_index: object,
) -> None:
    out = tmp_path / "run"
    pack = make_pack(tmp_path)
    reporter = RunReporter(out, pack)

    with pytest.raises(ValueError, match="warmup_index"):
        reporter.warmup_paths(
            pack.cases[0],
            warmup_index,  # type: ignore[arg-type]
        )


def test_record_can_include_reporter_owned_repetition(tmp_path: Path) -> None:
    out = tmp_path / "run"
    pack = make_pack(tmp_path)
    reporter = RunReporter(out, pack)
    req, resp = reporter.measured_paths(pack.cases[0], 2, 2)
    ar = make_adapter_result_for_paths(req, resp)

    record = reporter.record(
        pack.cases[0],
        ar,
        sample={"memory_mb": None, "gpu_memory_mb": None},
        repetition=2,
    )

    assert record["repetition"] == 2
    assert record["raw"]["request_path"] == "raw/capital.rep-002.request.json"


def test_record_can_include_workspace_metadata(tmp_path: Path) -> None:
    out = tmp_path / "run"
    pack = make_pack(tmp_path)
    reporter = RunReporter(out, pack)
    ar = make_adapter_result(out)

    record = reporter.record(
        pack.cases[0],
        ar,
        sample={"memory_mb": None, "gpu_memory_mb": None},
        workspace={
            "path": "workspace/capital/rep-001",
            "source_fixture_id": "repo",
            "source_path": "fixtures/repo",
        },
    )

    assert record["workspace"] == {
        "path": "workspace/capital/rep-001",
        "source_fixture_id": "repo",
        "source_path": "fixtures/repo",
    }
    jsonl_record = json.loads((out / "run.jsonl").read_text())
    assert jsonl_record["workspace"] == record["workspace"]


def test_record_can_include_patch_metadata(tmp_path: Path) -> None:
    out = tmp_path / "run"
    pack = make_pack(tmp_path)
    reporter = RunReporter(out, pack)
    ar = make_adapter_result(out)

    record = reporter.record(
        pack.cases[0],
        ar,
        sample={"memory_mb": None, "gpu_memory_mb": None},
        patch={"path": "patch/capital/rep-001.diff"},
    )

    assert record["patch"] == {"path": "patch/capital/rep-001.diff"}
    jsonl_record = json.loads((out / "run.jsonl").read_text())
    assert jsonl_record["patch"] == record["patch"]


def test_record_can_include_task_metadata(tmp_path: Path) -> None:
    out = tmp_path / "run"
    pack = make_pack(tmp_path)
    reporter = RunReporter(out, pack)
    ar = make_adapter_result(out)

    record = reporter.record(
        pack.cases[0],
        ar,
        sample={"memory_mb": None, "gpu_memory_mb": None},
        task={
            "stdout_path": "task/capital/rep-001.stdout.log",
            "stderr_path": "task/capital/rep-001.stderr.log",
        },
    )

    assert record["task"] == {
        "stdout_path": "task/capital/rep-001.stdout.log",
        "stderr_path": "task/capital/rep-001.stderr.log",
    }
    jsonl_record = json.loads((out / "run.jsonl").read_text())
    assert jsonl_record["task"] == record["task"]


@pytest.mark.parametrize("repetition", [0, -1, True, "1"])
def test_record_rejects_invalid_repetition(
    tmp_path: Path,
    repetition: object,
) -> None:
    out = tmp_path / "run"
    pack = make_pack(tmp_path)
    reporter = RunReporter(out, pack)

    with pytest.raises(ValueError, match="repetition"):
        reporter.record(
            pack.cases[0],
            make_adapter_result(out),
            sample={"memory_mb": None, "gpu_memory_mb": None},
            repetition=repetition,  # type: ignore[arg-type]
        )


def test_write_hardware_writes_json(tmp_path: Path) -> None:
    out = tmp_path / "run"
    pack = make_pack(tmp_path)
    reporter = RunReporter(out, pack)
    reporter.write_hardware({"hostname": "h", "platform": "darwin", "gpus": []})
    data = json.loads((out / "hardware.json").read_text())
    assert data["hostname"] == "h"


@pytest.mark.parametrize("telemetry", [float("nan"), float("inf"), float("-inf")])
def test_write_hardware_refuses_nonfinite_telemetry(
    tmp_path: Path, telemetry: float,
) -> None:
    out = tmp_path / "run"
    reporter = RunReporter(out, make_pack(tmp_path))
    valid = {"hostname": "test", "gpus": [{"model": "test-gpu", "vram_mb": 1024.5}]}
    reporter.write_hardware(valid)
    artifact = out / "hardware.json"
    previous = artifact.read_bytes()
    assert json.loads(previous) == valid

    with pytest.raises(ResultEncodingError, match=r"hardware\.json.*strict JSON"):
        reporter.write_hardware({"gpus": [{"vram_mb": telemetry}]})

    assert artifact.read_bytes() == previous


def test_write_run_metadata_writes_json(tmp_path: Path) -> None:
    out = tmp_path / "run"
    pack = make_pack(tmp_path)
    reporter = RunReporter(out, pack)
    reporter.write_run_metadata(
        {
            "runtime": {"name": "llama-server", "version": "9010"},
            "model": {"id": "qwen", "quantization": "Q4_K_M"},
        }
    )

    data = json.loads((out / "run-metadata.json").read_text())
    assert data["runtime"] == {"name": "llama-server", "version": "9010"}
    assert data["model"]["quantization"] == "Q4_K_M"


@pytest.mark.parametrize("reporter_writer", [False, True])
@pytest.mark.parametrize("limit", ["nodes", "depth"])
def test_metadata_writers_bound_expanded_tree_before_serializing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, reporter_writer: bool, limit: str,
) -> None:
    def write(metadata):
        if reporter_writer:
            RunReporter(tmp_path, make_pack(tmp_path)).write_run_metadata(metadata)
        else:
            run_metadata.write_run_metadata(tmp_path, metadata)

    shared = {"value": "sample"}
    small = {"extension": [shared, shared]}
    write(small)
    artifact = tmp_path / "run-metadata.json"
    previous = artifact.read_bytes()
    previous_entries = set(tmp_path.iterdir())
    assert json.loads(previous) == small

    nested = shared
    if limit == "nodes":
        monkeypatch.setattr(run_metadata, "MAX_RUN_METADATA_NODES", 15, raising=False)
        for _ in range(4):
            nested = [nested, nested]
    else:
        monkeypatch.setattr(run_metadata, "MAX_RUN_METADATA_DEPTH", 4, raising=False)
        for _ in range(4):
            nested = [nested]

    with patch.object(json, "dumps", wraps=json.dumps) as dumps:
        with pytest.raises(run_metadata.RunMetadataError, match="expanded.*limit"):
            write({"extension": nested})
        dumps.assert_not_called()
    assert artifact.read_bytes() == previous
    assert set(tmp_path.iterdir()) == previous_entries


def test_write_summary_includes_pack_and_case(tmp_path: Path) -> None:
    out = tmp_path / "run"
    pack = make_pack(tmp_path, scoring=Scoring(mode="contains", expected="Paris"))
    reporter = RunReporter(out, pack)
    reporter.record(
        pack.cases[0],
        make_adapter_result(out),
        sample={"memory_mb": None, "gpu_memory_mb": None},
    )
    reporter.write_summary({"hostname": "h", "platform": "darwin"})
    text = (out / "summary.md").read_text()
    assert "smoke-chat" in text
    assert "capital" in text
    assert "ollama-generate" in text


def test_write_summary_escapes_untrusted_model_cell(tmp_path: Path) -> None:
    from dataclasses import replace

    out = tmp_path / "run"
    pack = make_pack(tmp_path, scoring=Scoring(mode="contains", expected="Paris"))
    reporter = RunReporter(out, pack)
    hostile = "m|x <img src=y> [l](http://e)\n| injected |"
    reporter.record(
        pack.cases[0],
        replace(make_adapter_result(out), model=hostile),
        sample={"memory_mb": None, "gpu_memory_mb": None},
    )
    reporter.write_summary({"hostname": "h", "platform": "darwin"})
    text = (out / "summary.md").read_text()
    row = next(line for line in text.splitlines() if "ollama-generate" in line and "m\\|x" in line)
    assert "<img" not in text
    assert "&lt;img src=y&gt;" in row
    assert "\\[l\\](http://e)" in row
    assert "| injected |" not in text


def test_write_summary_includes_runtime_metadata_when_supplied(
    tmp_path: Path,
) -> None:
    out = tmp_path / "run"
    pack = make_pack(tmp_path, scoring=Scoring(mode="contains", expected="Paris"))
    reporter = RunReporter(out, pack)
    reporter.record(
        pack.cases[0],
        make_adapter_result(out),
        sample={"memory_mb": None, "gpu_memory_mb": None},
    )
    reporter.write_summary(
        {"hostname": "h", "platform": "darwin"},
        run_metadata={
            "runtime": {
                "name": "llama-server",
                "version": "9010",
                "options": {"ctx_size": 4096},
            },
            "model": {"id": "qwen", "quantization": "Q4_K_M"},
            "operating_conditions": {"thermal": "not captured"},
            "notes": "no intentional throttling setup",
        },
    )
    text = (out / "summary.md").read_text()

    assert "## Runtime Metadata" in text
    assert "Runtime: name=llama-server" in text
    assert "quantization=Q4_K_M" in text
    assert "Operating conditions: thermal=not captured" in text
    assert "Notes: no intentional throttling setup" in text


def test_write_summary_renders_metadata_and_hardware_as_literal_text(tmp_path: Path) -> None:
    out = tmp_path / "run"
    out.mkdir()
    reporter = RunReporter(out, make_pack(tmp_path))
    field = "**bold** `code` [link](target) <b>x</b> | pipe\n## injected"
    metadata = {
        "runtime": {"name": field},
        "model": {"id": field},
        "operating_conditions": {"thermal": field},
        "notes": "First *paragraph*.\r\nContinued with __text__.\r\n\r\n## Runtime Metadata\n| fake |",
    }
    reporter.write_run_metadata(metadata)
    reporter.write_summary(
        {
            "hostname": "host`name\n## injected",
            "platform": field,
            "cpu_model": field,
            "ram_mb": field,
            "gpus": [{"model": field, "vram_mb": field}],
        },
        run_metadata=metadata,
    )

    text = (out / "summary.md").read_text()
    assert text.splitlines().count("## Runtime Metadata") == 1
    assert "\n## injected" not in text
    assert "\n| fake |" not in text
    assert "Host: ``host`name ## injected``" in text
    escaped = r"\*\*bold\*\* \`code\` \[link\](target) &lt;b&gt;x&lt;/b&gt; \| pipe ## injected"
    for label in ("Host", "CPU", "RAM", "GPU", "Runtime", "Model", "Operating conditions"):
        assert escaped in next(line for line in text.splitlines() if line.startswith(f"{label}: "))
    assert (
        r"Notes: First \*paragraph\*. Continued with \_\_text\_\_." "\n\n"
        r"\## Runtime Metadata \| fake \|"
    ) in text
    assert json.loads((out / "run-metadata.json").read_text()) == metadata


def test_write_summary_includes_external_agent_model_call_summary(
    tmp_path: Path,
) -> None:
    out = tmp_path / "run"
    pack = make_pack(tmp_path, scoring=Scoring(mode="contains", expected="Paris"))
    reporter = RunReporter(out, pack)
    reporter.record(
        pack.cases[0],
        make_adapter_result(out),
        sample={"memory_mb": None, "gpu_memory_mb": None},
    )
    model_calls = out / "task" / "capital" / "rep-001.model-calls.jsonl"
    model_calls.parent.mkdir(parents=True)
    model_calls.write_text(
        json.dumps(
            {
                "schema_version": 1,
                "sequence": 1,
                "model": "test-model",
                "ok": True,
                "adapter": "example-local-http",
                "endpoint": "local-http",
                "response_format": "json_schema",
                "token_budget_field": "max_completion_tokens",
                "finish_reason": "stop",
                "duration_s": 0.25,
                "prompt_tokens": 4,
                "output_tokens": 6,
            }
        )
        + "\n",
        encoding="utf-8",
    )

    reporter.write_summary({"hostname": "h", "platform": "darwin"})
    text = (out / "summary.md").read_text()

    assert "## External-Agent Model Calls" in text
    assert (
        "| capital | 1 | 1 | 1 | 0 | 1 | 0 | 0 | test-model | "
        "example-local-http | local-http | 0.250000 | 4 | 6 | — | "
        "json_schema | max_completion_tokens | stop |"
    ) in text


def test_write_summary_renders_old_shape_model_call_labels_as_missing(
    tmp_path: Path,
) -> None:
    out = tmp_path / "run"
    pack = make_pack(tmp_path, scoring=Scoring(mode="contains", expected="Paris"))
    reporter = RunReporter(out, pack)
    reporter.record(
        pack.cases[0],
        make_adapter_result(out),
        sample={"memory_mb": None, "gpu_memory_mb": None},
    )
    model_calls = out / "task" / "capital" / "rep-001.model-calls.jsonl"
    model_calls.parent.mkdir(parents=True)
    model_calls.write_text(
        json.dumps(
            {
                "schema_version": 1,
                "sequence": 1,
                "model": "test-model",
                "ok": True,
                "adapter": "example-local-http",
                "endpoint": "local-http",
                "duration_s": 0.25,
                "prompt_tokens": 4,
                "output_tokens": 6,
            }
        )
        + "\n",
        encoding="utf-8",
    )

    reporter.write_summary({"hostname": "h", "platform": "darwin"})
    text = (out / "summary.md").read_text()

    assert (
        "| capital | 1 | 1 | 1 | 0 | 1 | 0 | 0 | test-model | "
        "example-local-http | local-http | 0.250000 | 4 | 6 | — | — | — | — |"
    ) in text


def test_write_summary_includes_repo_task_outcomes(tmp_path: Path) -> None:
    out = tmp_path / "run"
    pack = make_pack(tmp_path, scoring=Scoring(mode="contains", expected="Paris"))
    reporter = RunReporter(out, pack)
    patch_path = out / "patch" / "capital" / "rep-001.diff"
    patch_path.parent.mkdir(parents=True)
    patch_path.write_text("", encoding="utf-8")

    reporter.record(
        pack.cases[0],
        make_adapter_result(out),
        sample={"memory_mb": None, "gpu_memory_mb": None},
        repetition=1,
        patch={"path": "patch/capital/rep-001.diff"},
        repo_task={"status": "failed", "verify_exit_code": 1},
        scoring_override={"mode": "verify-script", "passed": False},
    )
    reporter.write_summary({"hostname": "h", "platform": "darwin"})
    text = (out / "summary.md").read_text()

    assert "## Repo-Task Outcome Summary" in text
    assert "| 1 | 0 | 1 | 0 | 0 | 0 | 0 |" in text
    assert "## Repo-Task Outcomes" in text
    assert (
        "| capital | 1 | failed | 1 | verify-script:fail | 0 | "
        "failed-no-mutation |"
    ) in text


def test_write_summary_model_call_error_uses_relative_path(
    tmp_path: Path,
) -> None:
    out = tmp_path / "run"
    pack = make_pack(tmp_path, scoring=Scoring(mode="contains", expected="Paris"))
    reporter = RunReporter(out, pack)
    reporter.record(
        pack.cases[0],
        make_adapter_result(out),
        sample={"memory_mb": None, "gpu_memory_mb": None},
    )
    model_calls = out / "task" / "capital" / "rep-001.model-calls.jsonl"
    model_calls.parent.mkdir(parents=True)
    model_calls.write_text("{}", encoding="utf-8")

    original_open = Path.open
    failures = []

    def unreadable(path: Path, *args, **kwargs):
        if path == model_calls:
            failures.append(path)
            raise OSError("permission denied")
        return original_open(path, *args, **kwargs)

    with patch.object(Path, "open", unreadable):
        reporter.write_summary({"hostname": "h", "platform": "darwin"})

    assert failures == [model_calls]
    text = (out / "summary.md").read_text()
    assert "task/capital/rep-001.model-calls.jsonl" in text
    assert str(out) not in text


def test_write_summary_distinguishes_repetitions(tmp_path: Path) -> None:
    out = tmp_path / "run"
    pack = make_pack(tmp_path, scoring=Scoring(mode="contains", expected="Paris"))
    reporter = RunReporter(out, pack)
    for repetition in (1, 2):
        req, resp = reporter.measured_paths(pack.cases[0], repetition, 2)
        reporter.record(
            pack.cases[0],
            make_adapter_result_for_paths(req, resp),
            sample={"memory_mb": None, "gpu_memory_mb": None},
            repetition=repetition,
        )

    reporter.write_summary({"hostname": "h", "platform": "darwin"})
    text = (out / "summary.md").read_text()

    assert "capital#1" in text
    assert "capital#2" in text


@pytest.mark.parametrize("replacement", [None, b"replacement stream\n"])
@pytest.mark.parametrize("operation", ["append", "summary"])
def test_reporter_requires_acknowledged_stream(tmp_path, replacement, operation):
    out = tmp_path / "run"
    reporter = RunReporter(out, make_pack(tmp_path))
    case = reporter.pack.cases[0]
    result = make_adapter_result(out)
    record = reporter.record(case, result, {})
    stream = out / "run.jsonl"
    previous = stream.read_bytes()
    retained = stream.rename(out / "retained.jsonl")
    if replacement is not None:
        stream.write_bytes(replacement)

    with pytest.raises(OSError, match=r"run\.jsonl"):
        if operation == "append":
            reporter.record(case, result, {})
        else:
            reporter.write_summary({})

    assert reporter.records == [record]
    assert retained.read_bytes() == previous
    if replacement is None:
        assert not stream.exists()
    else:
        assert stream.read_bytes() == replacement
    assert not (out / "summary.md").exists()


def test_reporter_retires_when_stream_is_exchanged_during_append(tmp_path, monkeypatch):
    out = tmp_path / "run"
    reporter = RunReporter(out, make_pack(tmp_path))
    case = reporter.pack.cases[0]
    result = make_adapter_result(out)
    record = reporter.record(case, result, {})
    stream = out / "run.jsonl"
    retained = out / "retained.jsonl"
    original_fsync = os.fsync

    def exchanging_fsync(fd):
        original_fsync(fd)
        if not retained.exists():
            stream.rename(retained)
            stream.write_bytes(b"")

    monkeypatch.setattr(os, "fsync", exchanging_fsync)
    with pytest.raises(OSError, match=r"run\.jsonl was exchanged") as raised:
        reporter.record(case, result, {})
    monkeypatch.setattr(os, "fsync", original_fsync)

    assert any("append landed in an exchanged stream" in note
               for note in raised.value.__notes__)
    assert reporter.records == [record]
    assert len(retained.read_bytes().splitlines()) == 2
    assert stream.read_bytes() == b""
    with pytest.raises(OSError, match=r"run\.jsonl"):
        reporter.record(case, result, {})
    with pytest.raises(OSError, match=r"run\.jsonl"):
        reporter.write_summary({})
    assert not (out / "summary.md").exists()


@pytest.mark.parametrize('failure', ['serialize', 'open', 'write', 'short', 'close'])
def test_record_failure_preserves_file_and_records(tmp_path, monkeypatch, failure):
    pack = make_pack(tmp_path)
    reporter = RunReporter(tmp_path / 'run', pack)
    result = make_adapter_result(reporter.output_dir)
    reporter.record(pack.cases[0], result, {})
    previous_bytes = reporter._jsonl_path.read_bytes()
    previous_records = list(reporter.records)
    original_open = os.fdopen
    injected = []

    class BrokenAppend:
        def __init__(self, file):
            self.file = file

        def __enter__(self):
            return self

        def __exit__(self, *args):
            self.file.close()
            if failure == 'close':
                injected.append('close')
                raise OSError('injected close failure')

        def __getattr__(self, name):
            return getattr(self.file, name)

        def write(self, payload):
            injected.append('write')
            if failure == 'close':
                return self.file.write(payload)
            self.file.write(payload[:10])
            self.file.flush()
            if failure == 'short':
                return 10
            raise OSError('injected write failure')

    def failing_open(fd, *args, **kwargs):
        if kwargs.get("closefd") is False:
            injected.append('open')
            if failure == 'open':
                raise OSError('injected open failure')
            return BrokenAppend(original_open(fd, *args, **kwargs))
        return original_open(fd, *args, **kwargs)

    with monkeypatch.context() as faults:
        if failure == 'serialize':
            result.backend = {'unserializable': object()}
        else:
            faults.setattr(os, 'fdopen', failing_open)
        expected_type = TypeError if failure == 'serialize' else OSError
        message = {
            'serialize': 'not JSON serializable', 'open': 'injected open failure',
            'write': 'injected write failure', 'short': 'Incomplete run.jsonl append',
            'close': 'injected close failure',
        }[failure]
        with pytest.raises(expected_type, match=message):
            reporter.record(pack.cases[0], result, {})
    if failure in ('write', 'short', 'close'):
        assert 'write' in injected
    if failure == 'close':
        assert 'close' in injected
    if failure == 'open':
        assert injected == ['open']
    assert reporter.records == previous_records
    assert reporter._jsonl_path.read_bytes() == previous_bytes
    result.backend = None
    reporter.record(pack.cases[0], result, {})
    persisted = [json.loads(line) for line in reporter._jsonl_path.read_text().splitlines()]
    assert persisted == reporter.records
    assert len(persisted) == 2
    reporter.write_summary({'hostname': 'test'})
    assert (reporter.output_dir / 'summary.md').read_text().count('| capital |') == 2


@pytest.mark.parametrize("target", ["artifact", "directory"])
def test_record_retires_reporter_after_append_descriptor_close_fails(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, target: str,
) -> None:
    pack = make_pack(tmp_path)
    reporter = RunReporter(tmp_path / "run", pack)
    result = make_adapter_result(reporter.output_dir)
    original_open = os.open
    original_close = os.close
    output_parent = reporter.output_dir.parent.resolve()
    target_fd = None

    def track_append_open(path, flags, mode=0o777, *, dir_fd=None):
        nonlocal target_fd
        fd = original_open(path, flags, mode, dir_fd=dir_fd)
        if ((target == "artifact" and path == "run.jsonl") or
                (target == "directory" and path == output_parent)):
            target_fd = fd
        return fd

    def fail_close(fd):
        original_close(fd)
        if fd == target_fd:
            raise OSError("injected descriptor close failure")

    with monkeypatch.context() as faults:
        faults.setattr(os, "open", track_append_open)
        faults.setattr(os, "close", fail_close)
        with pytest.raises(OSError, match="injected descriptor close failure"):
            reporter.record(pack.cases[0], result, {})

    persisted = (reporter.output_dir / "run.jsonl").read_bytes()
    (row,) = persisted.splitlines()
    assert json.loads(row)["case"] == pack.cases[0].id
    assert reporter.records == []
    with pytest.raises(OSError, match="uncertain"):
        reporter.record(pack.cases[0], result, {})
    with pytest.raises(OSError, match="uncertain"):
        reporter.write_summary({})
    assert (reporter.output_dir / "run.jsonl").read_bytes() == persisted
    assert not (reporter.output_dir / "summary.md").exists()


@pytest.mark.parametrize("failure", ["file", "directory", None])
def test_record_acknowledges_only_synced_appends(tmp_path, monkeypatch, failure):
    out = tmp_path / "run"
    pack = make_pack(tmp_path)
    reporter = RunReporter(out, pack)
    result = make_adapter_result(out)
    sync = os.fsync
    events = []

    def sync_append(fd):
        kind = "directory" if stat.S_ISDIR(os.fstat(fd).st_mode) else "file"
        events.append(kind)
        assert len(reporter.records) == 0
        assert json.loads((out / "run.jsonl").read_text())["case"] == pack.cases[0].id
        if kind == failure:
            raise OSError("synthetic sync failure")
        sync(fd)

    with monkeypatch.context() as patcher:
        patcher.setattr(os, "fsync", sync_append)
        if failure is not None:
            with pytest.raises(OSError, match="synthetic sync failure") as caught:
                reporter.record(pack.cases[0], result, {})
            assert any("durability uncertain" in note for note in caught.value.__notes__)
        else:
            record = reporter.record(pack.cases[0], result, {})
            assert reporter.records == [record]

    assert events == (["file"] if failure == "file" else ["file", "directory"])
    if failure is not None:
        assert reporter.records == []
        with pytest.raises(OSError, match="uncertain"):
            reporter.record(pack.cases[0], result, {})
        with pytest.raises(OSError, match="uncertain"):
            reporter.write_summary({})
        assert not (out / "summary.md").exists()
        assert len((out / "run.jsonl").read_text().splitlines()) == 1


@pytest.mark.parametrize("failure", ["truncate", "sync"])
def test_record_rollback_failure_reports_both_errors(tmp_path, monkeypatch, failure) -> None:
    pack = make_pack(tmp_path)
    reporter = RunReporter(tmp_path / 'run', pack)
    result = make_adapter_result(reporter.output_dir)
    reporter.record(pack.cases[0], result, {})
    previous_records = list(reporter.records)
    previous_bytes = reporter._jsonl_path.read_bytes()
    original_open = os.fdopen
    synced_files = []

    class BrokenWrite:
        def __init__(self, fd):
            self.fd = fd

        def __enter__(self):
            self.file = original_open(self.fd, 'a+b', buffering=0, closefd=False)
            return self

        def __exit__(self, *args):
            self.file.close()

        def __getattr__(self, name):
            return getattr(self.file, name)

        def write(self, payload):
            written = self.file.write(payload[:10])
            if failure == "sync":
                return written
            raise OSError('append failed')

    def fail_truncate(*args):
        raise OSError('rollback failed')

    def fail_sync(fd):
        synced_files.append(os.fstat(fd))
        raise OSError("rollback sync failed")

    with monkeypatch.context() as faults:
        faults.setattr(os, 'fdopen', lambda fd, *args, **kwargs: BrokenWrite(fd))
        if failure == "truncate":
            faults.setattr(os, "ftruncate", fail_truncate)
            message = "append failed"
        else:
            faults.setattr(os, "fsync", fail_sync)
            message = "Incomplete run.jsonl append"
        with pytest.raises(OSError) as caught:
            reporter.record(pack.cases[0], result, {})
    assert str(caught.value) == message
    assert any('rollback failed' in note and 'uncertain' in note for note in caught.value.__notes__)
    assert reporter.records == previous_records
    with pytest.raises(OSError, match='uncertain'):
        reporter.record(pack.cases[0], result, {})
    with pytest.raises(OSError, match='uncertain'):
        reporter.write_summary({})
    if failure == "sync":
        (synced,) = synced_files
        assert stat.S_ISREG(synced.st_mode)
        assert synced.st_size == len(previous_bytes)
        assert reporter._jsonl_path.read_bytes() == previous_bytes
    assert not (reporter.output_dir / "summary.md").exists()


@pytest.mark.parametrize("existing", [False, True])
@pytest.mark.parametrize("failure", ["write", "replace"])
def test_hardware_publication_failure_preserves_evidence(tmp_path, monkeypatch, existing, failure):
    out = tmp_path / "run"
    reporter = RunReporter(out, make_pack(tmp_path))
    reporter.record(make_pack(tmp_path).cases[0], make_adapter_result(out), sample={})
    run_bytes = (out / "run.jsonl").read_bytes()
    final = out / "hardware.json"
    old_bytes = b'{"hostname":"old"}\n'
    if existing:
        final.write_bytes(old_bytes)
    real_open = os.fdopen
    injected = []

    class PartialWrite:
        def __init__(self, stream):
            self.stream = stream

        def __enter__(self):
            return self

        def __exit__(self, *args):
            self.stream.close()

        def write(self, text):
            self.stream.write(text[:5])
            self.stream.flush()
            injected.append(True)
            raise OSError("injected partial write")

    def failing_open(fd, mode="r", *args, **kwargs):
        stream = real_open(fd, mode, *args, **kwargs)
        if failure == "write" and mode == "wb":
            return PartialWrite(stream)
        return stream

    def failing_replace(source, target, **kwargs):
        injected.append(True)
        raise OSError("injected replace failure")

    monkeypatch.setattr(os, "fdopen", failing_open)
    if failure == "replace":
        monkeypatch.setattr(os, "replace", failing_replace)
    with pytest.raises(OSError, match="injected"):
        reporter.write_hardware({"hostname": "new"})
    assert injected == [True]
    if existing:
        assert final.read_bytes() == old_bytes
    else:
        assert not final.exists()
    assert list(out.glob(".benchpack-*.tmp")) == []
    assert (out / "run.jsonl").read_bytes() == run_bytes


def test_hardware_serialization_failure_leaves_no_temporary(tmp_path):
    out = tmp_path / "run"
    reporter = RunReporter(out, make_pack(tmp_path))
    with pytest.raises(TypeError):
        reporter.write_hardware({"invalid": object()})
    assert not (out / "hardware.json").exists()
    assert list(out.glob(".benchpack-*.tmp")) == []


def test_hardware_temporary_collision_preserves_foreign_file(tmp_path, monkeypatch):
    import benchpack.safe_files as safe_files

    out = tmp_path / "run"
    reporter = RunReporter(out, make_pack(tmp_path))
    foreign = out / ".benchpack-fixed.tmp"
    foreign.write_text("foreign")

    class FixedId:
        hex = "fixed"

    monkeypatch.setattr(safe_files.uuid, "uuid4", lambda: FixedId())
    with pytest.raises(FileExistsError):
        reporter.write_hardware({"hostname": "new"})
    assert foreign.read_text() == "foreign"
    assert not (out / "hardware.json").exists()


def test_hardware_replacement_preserves_permissions_and_cleans_temporary(tmp_path):
    import stat

    out = tmp_path / "run"
    reporter = RunReporter(out, make_pack(tmp_path))
    final = out / "hardware.json"
    final.write_text('{"hostname":"old"}')
    final.chmod(0o640)
    reporter.write_hardware({"hostname": "new"})
    assert json.loads(final.read_text()) == {"hostname": "new"}
    assert stat.S_IMODE(final.stat().st_mode) == 0o640
    assert list(out.glob(".benchpack-*.tmp")) == []


@pytest.mark.parametrize('artifact', ['run.jsonl', 'summary.md', 'hardware.json', 'run-metadata.json'])
def test_reporter_refuses_redirected_artifacts(tmp_path, artifact):
    out = tmp_path / 'run'
    reporter = RunReporter(out, make_pack(tmp_path))
    result = make_adapter_result(out)
    sentinel = tmp_path / 'sentinel'
    sentinel.write_bytes(b'untouched')
    (out / artifact).symlink_to(sentinel)
    with pytest.raises(OSError):
        if artifact == 'run.jsonl':
            reporter.record(reporter.pack.cases[0], result, {})
        elif artifact == 'summary.md':
            reporter.write_summary({})
        elif artifact == 'hardware.json':
            reporter.write_hardware({})
        else:
            reporter.write_run_metadata({})
    assert sentinel.read_bytes() == b'untouched'
    assert reporter.records == []


@pytest.mark.parametrize('replacement', ['symlink', 'directory'])
def test_reporter_refuses_output_directory_exchange(tmp_path, replacement):
    out = tmp_path / 'run'
    reporter = RunReporter(out, make_pack(tmp_path))
    result = make_adapter_result(out)
    out.rename(tmp_path / 'original')
    target = tmp_path / 'target'
    target.mkdir()
    if replacement == 'symlink':
        out.symlink_to(target, target_is_directory=True)
    else:
        out.mkdir()
    with pytest.raises(OSError):
        reporter.record(reporter.pack.cases[0], result, {})
    with pytest.raises(OSError):
        reporter.write_summary({})
    assert list(target.iterdir()) == []
    assert reporter.records == []


@pytest.mark.parametrize('existing', [False, True])
@pytest.mark.parametrize('failure', ['write', 'short', 'flush', 'close', 'replace'])
def test_summary_failure_preserves_last_success(tmp_path, monkeypatch, existing, failure):
    out = tmp_path / 'run'
    reporter = RunReporter(out, make_pack(tmp_path))
    result = make_adapter_result(out)
    reporter.record(reporter.pack.cases[0], result, {})
    final = out / 'summary.md'
    previous = b'last successful summary\n'
    if existing:
        final.write_bytes(previous)
        final.chmod(0o640)
    unrelated = out / '.benchpack-unrelated.tmp'
    unrelated.write_bytes(b'foreign')
    persisted = (out / 'run.jsonl').read_bytes()
    original_fdopen = os.fdopen
    original_write_text = Path.write_text
    injected = []

    class BrokenStream:
        def __init__(self, stream):
            self.stream = stream
        def __enter__(self):
            return self
        def __exit__(self, *args):
            self.stream.close()
            if failure == 'close':
                injected.append(failure)
                raise OSError('injected close failure')
        def __getattr__(self, name):
            return getattr(self.stream, name)
        def write(self, data):
            if failure in {'write', 'short'}:
                self.stream.write(data[:5])
                injected.append(failure)
                if failure == 'short':
                    return 5
                raise OSError('injected write failure')
            return self.stream.write(data)
        def flush(self):
            if failure == 'flush':
                injected.append(failure)
                raise OSError('injected flush failure')
            return self.stream.flush()

    def stream(fd, *args, **kwargs):
        return BrokenStream(original_fdopen(fd, *args, **kwargs))
    def replace(*args, **kwargs):
        injected.append('replace')
        raise OSError('injected replace failure')
    def old_inplace(path, data, *args, **kwargs):
        if path == final:
            original_write_text(path, data[:5], *args, **kwargs)
            raise OSError('injected in-place write failure')
        return original_write_text(path, data, *args, **kwargs)

    with monkeypatch.context() as faults:
        faults.setattr(os, 'fdopen', stream)
        faults.setattr(Path, 'write_text', old_inplace)
        if failure == 'replace':
            faults.setattr(os, 'replace', replace)
        with pytest.raises(OSError):
            reporter.write_summary({})
    assert injected == [failure]
    assert final.read_bytes() == previous if existing else not final.exists()
    assert (out / 'run.jsonl').read_bytes() == persisted
    assert list(out.glob('.benchpack-*.tmp')) == [unrelated]
    reporter.write_summary({})
    assert '| capital |' in final.read_text()
    if existing:
        import stat
        assert stat.S_IMODE(final.stat().st_mode) == 0o640
    assert unrelated.read_bytes() == b'foreign'


def test_append_rollback_uses_owned_descriptor_after_path_exchange(tmp_path, monkeypatch):
    out = tmp_path / 'run'
    reporter = RunReporter(out, make_pack(tmp_path))
    result = make_adapter_result(out)
    reporter.record(reporter.pack.cases[0], result, {})
    previous = reporter._jsonl_path.read_bytes()
    retained = out / 'retained.jsonl'
    sentinel = tmp_path / 'sentinel'
    sentinel.write_bytes(b'untouched')
    original_fdopen = os.fdopen
    class BrokenStream:
        def __init__(self, fd, *args, **kwargs):
            self.stream = original_fdopen(fd, *args, **kwargs)
        def __enter__(self):
            return self
        def __exit__(self, *args):
            self.stream.close()
        def __getattr__(self, name):
            return getattr(self.stream, name)
        def write(self, data):
            self.stream.write(data[:10])
            reporter._jsonl_path.rename(retained)
            reporter._jsonl_path.symlink_to(sentinel)
            raise OSError('primary append failure')
    with monkeypatch.context() as faults:
        faults.setattr(os, 'fdopen', BrokenStream)
        with pytest.raises(OSError, match='primary append failure'):
            reporter.record(reporter.pack.cases[0], result, {})
    assert sentinel.read_bytes() == b'untouched'
    assert retained.read_bytes() == previous
    assert len(reporter.records) == 1
    with pytest.raises(OSError):
        reporter.record(reporter.pack.cases[0], result, {})


def test_reporter_refuses_hardlinked_append_target(tmp_path):
    out = tmp_path / 'run'
    reporter = RunReporter(out, make_pack(tmp_path))
    result = make_adapter_result(out)
    sentinel = tmp_path / 'sentinel'
    sentinel.write_bytes(b'untouched')
    os.link(sentinel, reporter._jsonl_path)
    with pytest.raises(OSError, match='single-link regular'):
        reporter.record(reporter.pack.cases[0], result, {})
    assert sentinel.read_bytes() == b'untouched'
    assert reporter.records == []
