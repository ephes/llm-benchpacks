# Architecture

## Components

`benchpack` should be a small CLI with six internal concepts:

- **Pack**: versioned workload definition, including static fixture metadata
  when a pack declares pack-local fixture files or directories.
- **Case**: one request or task inside a pack, optionally linked to top-level
  fixtures by id. For chat cases, `Case.prompt` is the final prompt after any
  referenced file fixtures have been appended.
- **Adapter**: runtime-specific request/response bridge.
- **Collector**: hardware, timing, and process/GPU metrics.
- **Reporter**: JSONL artifacts plus human-readable summaries and small
  runner-owned sibling artifacts.
- **Compare/report utilities**: read-only reporting over existing `run.jsonl`
  result directories plus optional per-run `hardware.json` and
  `run-metadata.json` files. Shared case grouping requires a nonblank string
  `case` on each result record before either renderer calculates summaries.
- **Local registry tools**: SQLite-backed indexing plus compact public bundle
  creation/validation over existing result directories. They validate
  normalized rows, record compact metadata, and leave benchmark outputs as the
  canonical evidence.

Repo-task execution adds responsibilities around the existing concepts rather
than changing the adapter boundary:

- **Workspace preparer**: implemented runner-owned responsibility that copies
  one declared `kind = "repo"` directory fixture into a run-owned disposable
  workspace for each measured repo-task execution.
- **Task executor or agent harness**: runner-side component that applies model
  or agent actions inside the prepared workspace. The current CLI default
  applies the first fenced `diff` or `patch` block from model output as either
  a unified diff or an explicitly marked full-file replacement block. A
  repo-task case may now explicitly declare
  `harness = { id = "fenced-patch" }` to select that same public compatibility
  executor, or `harness = { id = "external-agent" }` to route the task phase to
  a runner-owned subprocess argv loaded from `BENCHPACK_EXTERNAL_AGENT_ARGV`;
  absence keeps the same fenced-patch default. `harness.timeout_s` is an
  optional case-local task phase timeout for subprocess-backed task executors. A minimal
  internal agent-session
  harness path also exists behind this boundary for runner-side callers and
  tests, without manifest or CLI selection. Its runner-side request carries the
  prepared workspace path, case metadata, model output text, the run output
  directory, measured
  repetition, deterministic task log paths, and validated workspace-relative
  helpers for listing regular files and directories, checking file existence,
  reading or writing UTF-8 text, and deleting files; richer future harnesses
  may add pack metadata and model/adapter/endpoint/default context needed for
  harness-owned model calls.
  The harness may inspect and mutate only the prepared workspace and may write
  only the existing task logs under the run output directory; it must preserve
  pack fixtures, prompts, verifier scripts, and source docs. The implemented
  public manifest harness ids are `fenced-patch` and `external-agent`; unknown
  ids and harness declarations on non-`repo-task` cases are rejected. The
  external-agent subprocess slice stays behind this same boundary: richer
  runner-owned context such as pack metadata, prompt text, run metadata, and
  model/adapter/endpoint/defaults is passed through an explicit generated JSON
  context file, not as adapter schema fields. That context also exposes an
  optional runner-owned model-call JSONL artifact path for harness-owned model
  calls, without requiring the file or adding it to `run.jsonl`; when present,
  only allowlisted safe telemetry fields are summarized. Full external
  coding-agent harness production integration, task environment, retention,
  richer status/reporting, and pack-level harness defaults remain future work.
- **Verifier**: deterministic checker for measured repo-task outcomes, currently
  implemented for `verify-script`.
- **Artifact recorder**: reporter-side responsibility for explicit repo-task
  artifacts such as workspace metadata, patch diffs, execution logs, verifier
  output, and final status.

## Proposed Layout

```text
./
  benchpacks/
    smoke-chat/
    runtime-sweep/
    tool-json/
    desktop-django-wrap/
    patch-from-failure/
    endpoint-python-correctness/
    python-regression-fix/
    django-dashboard-regression-fix/
    mini-project-completion/
  src/
    benchpack/
      cli.py
      adapters/
        ollama_generate.py
        openai_chat.py
      packs.py
      results.py
      run_metadata.py
      compare.py
      report.py
      registry.py
      hardware.py
  scripts/
    benchpack-tmux-matrix
    run-agent-wrap-oneshot
  config/
    providers/  # optional ignored local provider snippets, if adopted
  docs/
    specification.md
    architecture.md
    implementation-plan.md
    benchpack-format.md
    hardware-targets.md
    decisions.md
    spec-log.md
    run-log.md
  results/
    .gitkeep
    agent-wrap-oneshot/
```

`scripts/run-agent-wrap-oneshot` is intentionally outside the pack runner for
now. It drives a real external coding agent through the original
`desktop-django-starter` wrap skill prompt, mutates a disposable checkout, and
then verifies the generated Electron app. That makes it useful as hard
agent-workflow evidence, but it is not the prompt-only `desktop-django-wrap`
pack and does not write `run.jsonl`. New artifacts from that helper live under
`results/agent-wrap-oneshot/<label>/` in this repository. The
`desktop-django-starter` repository remains the source of the workload prompt
and reference Electron shell; historical `.bench-qwen36` artifacts there are
legacy scratch from the Qwen3.6 campaign and should not be the default result
root for new runs.

## Execution Flow

1. Load a benchmark pack and select cases.
2. Validate declared fixture metadata, pack-relative fixture paths, and any
   case-level fixture refs against the pack's top-level fixture ids. Referenced
   file fixtures are read as UTF-8 and appended to the loaded case prompt in
   `fixture_refs` order with stable delimiters. Referenced directory fixtures,
   including static repo snapshots used by chat cases, remain metadata-only and
   are not copied, executed, injected, mutated, or attached to adapter requests.
3. If any loaded case explicitly selects `harness.id = "external-agent"`, load
   and validate `BENCHPACK_EXTERNAL_AGENT_ARGV` as a JSON array of non-empty
   strings without NUL bytes before run output directory creation or adapter
   calls.
4. Load runtime adapter configuration.
5. Optionally load and validate a user-supplied runtime metadata JSON object
   when `--run-metadata` is provided. This is explicit user input, not runtime
   autodiscovery.
6. Capture host metadata.
7. For each non-repo-task case, run pack-requested warmup executions first.
   Packs with `repo-task` cases and `defaults.warmup > 0` are rejected before
   execution in this slice.
8. For `repo-task` measured executions only, validate that the case references
   exactly one `kind = "repo"` directory fixture, copy it to
   `workspace/<case-id>/rep-NNN/` under the run output directory. Repo-task
   warmups are rejected for now.
9. Execute the pack-requested measured repetitions, streaming when supported.
   Runner-level adapter compatibility options, such as the `openai-chat`
   streaming usage mode, are merged into a per-request defaults copy so the
   loaded pack defaults are not mutated.
10. Persist raw requests and responses for warmups and measured executions.
11. For measured `repo-task` executions only, invoke the internal task executor
   boundary. Current CLI runs use the default executor, or the same executor
   when the case explicitly declares `harness = { id = "fenced-patch" }`. That
   executor extracts the first fenced `diff` or `patch` block from model output,
   applies it as a unified diff or an explicit
   `*** Begin File: <repo-relative-path>` replacement block in the prepared
   workspace, and writes deterministic task stdout/stderr logs. Missing or
   unapplicable patches and invalid replacement blocks are logged and do not
   crash the benchmark row. If the case declares `harness.timeout_s`, the
   fenced executor passes that timeout to the unified diff preflight and apply
   calls. Preflight tries `git apply --check --recount` first, then falls back
   to standard `git apply --check` if recount rejects the diff; the apply call
   uses the successful mode. The timeout budget is passed independently to
   each subprocess call, not shared across the whole fenced-patch phase.
   `--recount` lets the runner apply otherwise valid LLM-generated diffs whose
   hunk line counts are inaccurate. A preflight timeout leaves the workspace
   unchanged and is logged as a task outcome; an apply timeout after preflight
   is a runner failure because partial mutation cannot be ruled out.
   When the case declares `harness = { id = "external-agent" }`, the CLI passes
   the preloaded runner-owned subprocess argv to `ExternalProcessHarness`, which
   writes `task/<case-id>/rep-NNN.context.json` as runner-owned harness input,
   exposes optional model-call telemetry at
   `task/<case-id>/rep-NNN.model-calls.jsonl` through that context, appends
   workspace, case, output directory, repetition, and context-path arguments,
   runs without a shell, captures existing task logs, and treats clean nonzero
   exits or process-group-cleaned timeouts as task outcomes.
   Runner-side code can
   supply an internal agent-session harness behind this same boundary without
   changing the adapter request shape or public result row shape by default, but
   direct internal harness callables reject `task_timeout_s`.
12. Apply implemented deterministic scoring for measured executions when the
   pack declares it. For measured `repo-task` executions with
   `scoring.mode = "verify-script"`, the runner executes the verifier after
   patch capture and before recording the result row, using any verifier-only
   environment overlay declared in the effective scoring table.
13. Normalize metrics, resources, and scoring into `run.jsonl` for measured
   executions. Measured repo-task records also include the prepared workspace
   metadata needed to locate the run-owned copy, the run-relative patch
   artifact path, task log artifact paths, verifier artifact paths, and final
   verifier status when `verify-script` is used.
14. Write `hardware.json`, optional `run-metadata.json`, and `summary.md`.
    `run-metadata.json` is intentionally a sibling artifact rather than a
    repeated per-row field so compare medians and row contracts remain focused
    on measured execution data.

Adapters still receive a loaded prompt and return the existing result envelope.
Workspace, patch paths, and user-supplied runtime metadata are not passed to
adapters.

## Repo-Task Flow

Current `repo-task` execution inserts workspace preparation after pack loading
and before each measured adapter execution:

1. The pack loader validates fixture declarations and refs only. It does not
   copy directories, choose workspace paths, execute verifiers, or mutate
   source fixtures.
2. The runner identifies the case's single primary `kind = "repo"` directory
   fixture and creates a fresh run-owned workspace under the output directory.
3. The workspace preparer rejects absolute symlinks and symlinks escaping the
   source repo fixture, then copies it into that workspace and copies the
   published generation to runner-owned `baseline/<case-id>/rep-NNN/` before
   model execution. The fixture remains manifest provenance; capture reads only
   the retained baseline. Harnesses must not mutate fixtures or baselines.
4. The adapter continues to handle model/runtime calls. The adapter boundary
   remains unchanged; adapters do not receive workspace paths, learn pack
   fixture semantics, or write repository files directly.
5. After the adapter call, the runner invokes the internal task executor
   boundary. The default CLI executor extracts the first fenced code block
   whose info string is exactly `diff` or `patch` from
   `AdapterResult.output_text`. The block body is treated as a unified diff or
   an explicitly path-marked full-file replacement and applied from the
   prepared workspace root. Non-matching fences are ignored. Missing blocks,
   rejected or unapplicable diffs, and invalid replacement blocks are
   deterministic task stderr outcomes, not runner crashes. `harness.timeout_s`,
   when present, bounds the fenced executor subprocess calls for unified diff
   application. Unified diff application tries `git apply --recount` before
   the standard apply path to avoid partial edits from otherwise valid model
   diffs with wrong hunk counts while preserving compatibility with diffs that
   standard `git apply` accepts. The declared timeout is applied separately to
   each preflight or apply subprocess call. A `git apply --check` timeout
   leaves the workspace unchanged and is logged in task stderr. A timeout
   during the actual `git apply` after preflight is a runner failure because
   the workspace state may be partial.
6. For `harness = { id = "external-agent" }`, the CLI routes the task phase to
   the runner-owned external subprocess harness. The argv comes from
   `BENCHPACK_EXTERNAL_AGENT_ARGV`, not from the manifest. The runner appends
   `--workspace`, `--case`, `--output-dir`, `--repetition`, and `--context`
   pointing at `task/<case-id>/rep-NNN.context.json`, runs without a shell in
   the prepared workspace, and captures stdout/stderr to the existing task
   logs. The context JSON includes pack/case metadata, the loaded prompt,
   fixture inventory, prepared workspace and task-log paths, optional
   `run-metadata.json` path, optional model-call JSONL path, and selected
   adapter/model/endpoint/defaults. If `openai-chat` auth is configured, those
   defaults may include the configured environment variable name, but never the
   bearer token value. When `harness.timeout_s` is set, the
   subprocess starts in a POSIX process group/session; on timeout, the runner
   terminates that process group, waits a short bounded grace period, escalates
   to a kill signal when needed, and then writes the existing task logs.
7. An internal agent-session harness can occupy the same runner-owned task
   phase when supplied by runner-side code. It receives the prepared workspace
   path, case metadata, model output text, output directory, repetition, and
   task log paths, plus validated workspace-relative helpers for listing
   regular files and directories, checking file existence, reading or writing
   UTF-8 text, and deleting files.
   File listings are deterministic sorted POSIX workspace-relative paths and
   observe files created earlier in the same harness invocation. Symlinks to
   regular files are listed only when their target resolves inside the prepared
   workspace. Directory listings are deterministic sorted POSIX
   workspace-relative paths, include nested directories, exclude the workspace
   root, files, and symlinks including symlinks to directories, and observe
   directories created earlier in the same harness invocation. Existence checks
   return true only for regular files, including in-workspace symlinks to
   regular files, and false for missing paths or directories. Delete checks use
   the same boundary, return true after deleting an existing regular file or
   in-workspace symlink-to-file workspace entry, return false for missing paths
   and directories, and unlink symlink entries without deleting their targets.
   Future harnesses may also receive pack metadata and
   model/adapter/endpoint/default context as needed. It may inspect and mutate
   only the prepared workspace and may write only the existing task logs under
   the run output directory. It must not mutate pack-owned fixtures, prompts,
   verifier scripts, source docs, or adapter/result schemas by default. The
   task log paths in step 7 remain stable for future harnesses unless a later
   result-schema slice changes them deliberately. Harness failures that prevent
   the runner from writing required artifacts, including unsafe or unreadable
   workspace helper paths, unsafe deletes, delete `OSError`s, or failed
   workspace listing, remain runner failures;
   ordinary task outcomes should be captured through the existing task logs
   until a later status-reporting slice proves a new row field is necessary.
   Direct internal harness callables cannot be combined with task timeout,
   because in-process Python callables cannot be safely preempted.
8. The task phase writes `task/<case-id>/rep-NNN.stdout.log` and
   `task/<case-id>/rep-NNN.stderr.log` artifacts. Successful application writes
   a short stdout message and leaves stderr empty; no-patch or failed-apply
   outcomes leave the workspace unchanged and explain the outcome in stderr.
   External-agent subprocess output is captured verbatim through these same
   stdout/stderr task logs.
9. After task executor completion, the runner compares the retained prepared
   baseline to the workspace with a deterministic directory diff and writes
   `patch/<case-id>/rep-NNN.diff` beside `raw/`. Empty changes create an empty
   patch. Bounded reads, entry/line/input/output ceilings and a capture-wide
   line-pair budget bound memory and repetitive diff work (limits in the
   specification). A ceiling failure reports retained paths and publishes no
   patch or measured row. Baseline-copy failures abort before model execution.
10. For measured repo-task executions with `scoring.mode = "verify-script"`, the
   verifier consumes the prepared workspace, case metadata, pack metadata,
   source fixture id, patch artifact path, and requested output path as
   command-line arguments. It returns deterministic status through its process
   exit code and may write structured JSON. The runner enforces the effective
   `verify-script` scoring timeout, defaulting to `300.0` seconds when
   `scoring.timeout_s` is absent. If the effective scoring table declares
   `environment`, the runner overlays those string entries onto a copy of the
   runner environment for the verifier subprocess; when it is absent, the
   subprocess inherits the environment as before. The runner captures verifier
   stdout/stderr as explicit artifacts and corrects or creates the structured
   JSON so `exit_code` and `passed` match the process result or timeout
   outcome.
11. The reporter records normalized workspace metadata, `patch.path`, `task`,
   `verify`, `repo_task`, and top-level `scoring` for measured repo-task
   `verify-script` rows.
12. Cleanup is still planned. Retaining `workspace/` for debugging should be an
   explicit option; otherwise large workspaces and logs should stay out of
   curated commits.

Repo-task artifacts live beside, not inside, `raw/`. The `raw/` directory
remains for model request/response payloads. Current repo-task artifacts are
`workspace/`, `baseline/<case-id>/rep-NNN/`, `patch/<case-id>/rep-NNN.diff`,
`task/<case-id>/rep-NNN.{stdout.log,stderr.log}`, public external-agent
`task/<case-id>/rep-NNN.context.json` context inputs, optional public
external-agent `task/<case-id>/rep-NNN.model-calls.jsonl` model-call logs, and
`verify/<case-id>/rep-NNN.{json,stdout.log,stderr.log}`. Task logs now describe
the executor-owned task phase: the default fenced unified-diff or explicit
replacement-file extraction/application phase for default CLI runs, the public
external-agent subprocess phase, or an internal harness phase when runner-side
code supplies one. A later full agent harness may replace or extend that phase
without changing the adapter or reporter boundaries.

Public harness selection is a manifest-format concern, not an adapter concern.
The implemented public shape is an explicit `harness = { id = "..." }` table on
`repo-task` cases, optionally with `timeout_s`:
`harness = { id = "fenced-patch", timeout_s = 5 }` or
`harness = { id = "external-agent", timeout_s = 120 }`. `fenced-patch`
preserves the current compatibility behavior by routing to the existing fenced
`diff`/`patch` executor. When the field is absent, the same fenced executor
remains the default. `external-agent` routes to a runner-owned subprocess argv
loaded from `BENCHPACK_EXTERNAL_AGENT_ARGV`. Selection is not inferred from
model names, adapters, endpoints, fixture shape, verifier choice, host
environment, or pack id. Unknown ids are rejected by the manifest loader and
again at the task-executor boundary if they somehow reach it.

This selection leaves adapter request/result schemas, raw request/response
paths, task log paths, patch capture after the task phase, verifier execution
after patch capture, and existing measured row shapes unchanged. Normal adapter
schemas remain unchanged by default; the generated external-agent context file
is harness input and is not duplicated into `run.jsonl`; the optional
model-call JSONL path exposed through that context is not required,
pre-created, or added to `run.jsonl`. When present, allowlisted safe telemetry
is summarized in `summary.md` and `benchpack report`. Harness-owned model
calls are runner/harness concerns rather than normal adapter request fields.
The recommended JSONL line shape starts with
`{"schema_version":1,"sequence":1,"model":"test-model","ok":true}`, but the
runner validates only safe summary fields from that file. External harnesses
may mutate only the prepared workspace and write only allowed run-output
artifacts.
Pack-owned fixtures, prompts, verifier scripts, source docs, and raw model
artifacts remain immutable or runner-owned. Task
environment, retention, richer task status/reporting, pack-level harness
defaults, full production external coding-agent integration, and repo-task warmups
remain separate future design and implementation slices.

The external-agent invocation is still a runner-side task phase, not a manifest
command runner. The public subprocess argv receives explicit runner-owned
arguments for prepared workspace, case id, output directory, repetition, and
`--context <path>`. That JSON context is versioned and contains pack metadata,
loaded prompt text, fixture/source-repo metadata, selected harness options,
optional run metadata path, selected model, adapter id, endpoint argument,
defaults, compatibility options, and an optional
`task/<case-id>/rep-NNN.model-calls.jsonl` path as explicit harness input. That
optional JSONL file is a harness-owned artifact when written; it is not
required, pre-created, or added to `run.jsonl`. The runner validates only the
recommended safe telemetry fields for aggregate summaries and counts invalid
or unsafe lines without echoing their payloads. The recommended JSONL shape
uses one object per model call with `schema_version`, `sequence`, `model`, and
`ok` as the minimal fields and optional timing/token/error fields when safe.
The default shape should not contain full prompts, full responses, request
bodies, headers, environment variables, API keys, bearer tokens, or
credentials. Those calls do not become
normal adapter calls, do not change adapter envelopes, do not add `run.jsonl`
fields, and do not write normal `raw/` artifacts unless a later schema slice
defines that mapping.

The source-controlled `openai-direct-edit-agent.py` example is a live wrapper
over this public handoff for authenticated OpenAI-compatible endpoints. Its
direct-edit payload is a JSON object containing full-file replacements for
prompt-allowed workspace paths. The wrapper validates all replacement entries
before mutating the workspace, rejects duplicate or disallowed paths, and
restores original file contents when a filesystem write fails during
application. These wrapper checks are example-owned output-contract behavior;
they do not add runner result fields or change adapter envelopes.

External harness process failures divide the same way as current task execution.
Unsafe paths, unwritable required logs, inability to stop a subprocess process
group, or failure to preserve the workspace/output boundary are runner failures.
A harness that exits nonzero, times out after the runner has stopped its
process group and closed logs, or
leaves a workspace that fails verification is a task outcome represented by the
existing task logs, patch artifact, verifier artifacts, `repo_task` verifier
status, and top-level scoring. `harness.timeout_s` remains a task-phase timeout,
not a verifier timeout and not an adapter request timeout.

Measured repo-task `verify-script` result rows contain workspace metadata,
patch artifact metadata, task log metadata, verifier artifact metadata, final
repo-task verifier status, and `verify-script` scoring. Repo-task rows using
prompt-output scoring still omit `verify` and `repo_task`, and current chat
cases do not use this flow. Verifier environment configuration stays on the
execution side of the boundary: it is not added to adapter requests, normalized
result rows, or reporter-owned repo-task objects.

`summary.md` and `benchpack report` derive report-only repo-task outcome
summary and detail tables from those existing fields plus the patch artifact
size and patch-file paths. The tables make empty workspace diffs,
source-file mutations, generated/non-source-only mutations, and unknown
patch-artifact state visible, and count those outcomes per run. `benchpack
report` also adds an aggregate count across the included result set, without
changing the `run.jsonl` schema. The current labels are `passed`,
`failed-no-mutation`, `failed-source-mutation`,
`failed-non-source-mutation`, and `failed-unknown-mutation`.

## Result Record Envelope

Each line of `run.jsonl` is a result record. The record is the union of three
contributions — adapter, collector, and reporter — with a clear split of
responsibility so that adapter code never needs to read the pack manifest,
sample host resources, or compute derived metrics.

### Adapter return payload

The runtime adapter returns only fields the backend can supply directly:

- `adapter`, `endpoint`, `model`, `ok`
- `timing.wall_s`, `timing.ttft_s`, `timing.prefill_tps`, `timing.decode_tps`
- `tokens.prompt`, `tokens.output`, `tokens.cached_prompt`
- `raw.request_path`, `raw.response_path`
- optional `backend` table for backend-specific fields the adapter wants to
  preserve verbatim

`tokens.cached_prompt` is the backend-reported count of prompt tokens served
from prompt cache when the adapter can identify an equivalent field. It is
`null` when unavailable. The initial source is OpenAI-compatible
`usage.prompt_tokens_details.cached_tokens`; Ollama native timing fields are not
treated as cache counts.

`endpoint` describes the resolved origin/path the adapter actually called (after appending
`/v1/chat/completions`, `/api/generate`, etc. to the user's `--endpoint`
argument). Both core adapters omit userinfo, queries and fragments from this
public description while transport keeps its configured credentials/query.
The public projection does not change transport URL resolution.
The reporter copies this projection into JSONL; reports and registry imports
therefore receive the same sanitized endpoint description for newly recorded runs.
It is recorded so result records remain unambiguous when the same
adapter/model points at different local servers.

Transport-only adapter configuration is not part of the adapter result
payload. For example, `openai-chat` may receive an explicit auth environment
variable name through adapter defaults and send a bearer token in HTTP headers,
but the runner does not serialize the resolved header. The CLI validates the
endpoint before replacing output; the adapter repeats validation before raw I/O.
For OpenAI, userinfo and malformed URLs are refused; authenticated transport requires HTTPS
except for explicit loopback development. Compact errors contain only fixed
categories/statuses. Backend bodies and exceptions remain in private raw
response artifacts and may echo secrets, so those artifacts require inspection
and redaction before sharing. External-agent context retains the full endpoint
for harness transport fidelity; it is private when it contains query credentials.


### Collector sample

The collector samples host and process resources during the run. All fields
are best-effort: missing values are written as `null` rather than blocking the
run.

- `resources.memory_mb` — peak RSS of the runtime process when observable
- `resources.gpu_memory_mb` — peak GPU memory in MB when a GPU is present
- optional `resources.backend` for backend-specific samples (powermetrics on
  macOS, `nvidia-smi` on Linux)

### Reporter additions

The reporter wraps the adapter payload and collector sample before writing them
to `run.jsonl`:

- `pack.id`, `pack.version` — copied from the loaded manifest
- `case` — the case id from the manifest
- `repetition` — a 1-based integer only when the pack requests more than one
  measured repetition
- `workspace` — present only for measured `repo-task` records, with
  `path`, `source_fixture_id`, and `source_path`
- `patch` — present only for measured `repo-task` records, with `path`
- `task` — present only for measured `repo-task` records, with `stdout_path`
  and `stderr_path`
- `verify` — present only for measured `repo-task` records using
  `verify-script`, with `path`, `stdout_path`, and `stderr_path`
- `repo_task` — present only for measured `repo-task` records using
  `verify-script`, with `status` and `verify_exit_code`
- `timing.total_tps` — derived as `tokens.output / timing.wall_s`
- `scoring` — the result of the configured scoring mode (see
  `docs/benchpack-format.md`); `null` when mode is `none` or absent. Current
  executable prompt-output modes are `contains` substring checks, `regex`
  checks using Python `re.search` with the pack-provided pattern, and
  `json-schema` checks that parse adapter output text as JSON and validate it
  against a pack-local schema subset. Failed `json-schema` scoring envelopes
  include `error`, a compact string describing the invalid JSON or first schema
  mismatch. For measured repo-task `verify-script` rows, the runner sets
  scoring from the verifier exit code.

Adapters do not produce or read these fields. The reporter is also where pack
id/version get attached for cross-run comparison.

The reporter encodes each row as strict JSON before opening the append target.
Nonfinite optional timing, token, and resource values become `null`. Any other
nonfinite value, including one in the backend table or scoring object, causes
an encoding error and leaves previously written rows intact.

Warmup executions are runner/reporter concerns. They call the same adapter and
write raw artifacts under `raw/`, but they do not produce result records and are
not scored.

User-supplied run metadata is a sibling artifact, not a record contribution.
When provided, the runner writes `run-metadata.json` beside `hardware.json`.
The object may describe runtime/server name and version, server command,
runtime options, model id/source/quantization/checksum, and operating
conditions such as power, thermal, and background load. It is not passed to
adapters and is not duplicated into measured rows.

The repo-task `workspace` object is deliberately narrow:
`workspace.path` is relative to the run output directory and uses
`workspace/<case-id>/rep-NNN`; `workspace.source_fixture_id` is the referenced
repo fixture id; and `workspace.source_path` is the pack manifest fixture path.
Chat records do not include `workspace`, even when they reference repo
directory fixtures as metadata.

The repo-task `patch` object is also deliberately narrow: `patch.path` is
relative to the run output directory and uses `patch/<case-id>/rep-NNN.diff`.
The patch file is written for every measured repo-task execution, including
no-change executions where the file is empty. Chat records do not include
`patch`, even when they reference repo directory fixtures as metadata.

The repo-task `task` object is deliberately narrow:
`task.stdout_path` and `task.stderr_path` are relative to the run output
directory and use `task/<case-id>/rep-NNN.stdout.log` and
`task/<case-id>/rep-NNN.stderr.log`. The log files are written for every
measured repo-task execution. They record only the current internal executor
phase: fenced unified-diff or explicit replacement-file application for current
CLI runs, or an internal harness phase when supplied by runner-side code. Chat
records do not include `task`, even when they reference repo directory fixtures
as metadata.

The repo-task `verify` object is deliberately narrow: `verify.path`,
`verify.stdout_path`, and `verify.stderr_path` are relative to the run output
directory and use `verify/<case-id>/rep-NNN.json`,
`verify/<case-id>/rep-NNN.stdout.log`, and
`verify/<case-id>/rep-NNN.stderr.log`. Chat records do not include `verify`.

The repo-task `repo_task` object is deliberately narrow:
`repo_task.status` is `"passed"` when the verifier exit code is `0` and
`"failed"` for any nonzero exit code or verifier timeout.
`repo_task.verify_exit_code` records the integer process exit code, or `null`
when the verifier timed out and no exit code exists. Chat records do not
include `repo_task`.

### Combined record

```json
{
  "pack": { "id": "smoke-chat", "version": "0.1.0" },
  "case": "capital",
  "adapter": "ollama-generate",
  "endpoint": "http://localhost:11434/api/generate",
  "model": "qwen3-coder",
  "ok": true,
  "timing": {
    "wall_s": 4.21,
    "ttft_s": 0.48,
    "prefill_tps": 950.0,
    "decode_tps": 42.0,
    "total_tps": 45.6
  },
  "tokens": { "prompt": 32768, "output": 192, "cached_prompt": null },
  "resources": {
    "memory_mb": 6234,
    "gpu_memory_mb": 14820
  },
  "scoring": {
    "mode": "contains",
    "passed": true
  },
  "raw": {
    "request_path": "raw/case-001.request.json",
    "response_path": "raw/case-001.response.json"
  }
}
```

## Hardware Metadata

Malformed, nonfinite or negative memory evidence and empty core counts are
unavailable (`null`); other valid metadata survives. Command/file decoding
failures are isolated at the evidence boundary.


Host metadata should be best-effort and never block a run unless the user requests
strict mode.

On macOS:

- `sysctl`, including CPU, memory, and hardware model identifiers when
  available
- `system_profiler SPHardwareDataType` for Apple chip/model fallback metadata
- `system_profiler SPDisplaysDataType` for GPU model names
- `powermetrics` only when explicitly enabled

On Linux:

- `lscpu`
- `free`
- `nvidia-smi` when available
- `/etc/os-release` through a bounded regular-file read, with symlink support

## Compare Flow

`benchpack compare` is intentionally outside the execution flow. It does not
load adapters, collect hardware, execute packs, write result artifacts, or read
ignored `raw/` files. It reads each input directory's `run.jsonl`, preserves the
record dictionaries as loaded, groups by pack-scoped case identity (pack id,
case id) and input run in a single pass per run, and renders a
stdout-only table of median wall time, TTFT, decode TPS, total TPS, and output
tokens. It also reports median numeric `tokens.prompt`, median numeric
`tokens.cached_prompt`, and cache metadata coverage, expressed as valid
cached-token rows over successful rows, for each case/run group. When both
counts are valid individually, a cached count above the row's prompt count
is excluded from the cached median and coverage. It computes median
numeric `timing.prefill_tps` but renders that median only when the case-level
`prefill parity` status is `comparable`.

The shared metric filter excludes booleans, nonnumeric/nonfinite values,
negative timing/rates, fractional or negative token counts, and token integers that
cannot convert exactly to finite floats without modifying loaded records or
input artifacts. Groups with no valid samples render `—`. JSON decoding rejects
nonfinite constants and overflowing exponents at every depth. These errors and
Python's integer digit limit produce a `CompareError` with the file and physical
line before aggregation.
The shared loader reads binary lines with a 1 MiB physical-line byte limit
(including line endings), 64 MiB total bytes per run including blank lines,
and 100,000 retained JSON objects. It checks byte budgets before decoding and the record count before parsing
or appending the next record, including for files that grow during reading. I/O
and UTF-8 errors also become `CompareError`. Registry and bundle preflight use
this loader before any database mutation. Split larger historical runs into
separate result directories before comparison or import.

For multiple compare/report inputs, the reader uses the same descriptor stat
for the initial read fence and later alias checks. A repeat device/inode pair
is deduplicated only when size and nanosecond mtime/ctime still agree.

The compare utility warns when pack ids or versions differ. The `prefill_tps
med` column requires matching case-level pack versions and explicit prompt-cache
parity. Non-comparable cases render `—` even when `timing.prefill_tps` values
exist in `run.jsonl`. New rows may carry `tokens.prompt` and
`tokens.cached_prompt`, but old rows may lack one or both fields and missing
values do not prove parity. Cache warnings are derived only from normalized
`run.jsonl` rows: compare warns when cache metadata is incomplete for a case,
when prompt-token medians differ across compared runs for a case with complete
numeric `tokens.prompt` coverage, and when complete cached prompt-token medians
differ. Prompt-token coverage is used as a warning gate but is not rendered as a
separate coverage column. It also computes one case-level `prefill parity`
status from the same summaries and repeats it on every run row for that case.
The status priority is `missing-case`, `no-success`, `pack-version-diff`,
`prompt-missing`, `prompt-mixed`, `prompt-diff`, `cache-missing`, `cache-mixed`,
`cache-diff`, then `comparable`, so cache parity is considered only after case,
version and prompt parity hold. Missing case/run groups suppress prompt-token
and cached-token median mismatch warnings for that case. Compare
does not read `raw/` files or infer prompt/cache state from timing or prompt
shape.

## Report Flow

`benchpack report` is also outside the execution flow. It reads existing result
directories, loads `run.jsonl` through the same loader as compare, optionally
reads sibling `hardware.json`, `run-metadata.json`, and optional external-agent
model-call JSONL artifacts under `task/`, and writes Markdown to stdout only.
Missing `hardware.json`, `run-metadata.json`, or model-call logs is tolerated
because older or pulled-back compare inputs may contain only `run.jsonl`.

When invoked with `--set <manifest.toml>`, the report command first loads a
small source TOML report-set manifest with `version = 1` and `result_dirs =
[...]`, resolves relative entries against the manifest file's parent directory,
and passes those paths to the same result-directory loader used by positional
report inputs. This is only a read-only input expansion step. The manifest
loader does not execute packs, start runtimes, contact remote hosts, copy
results, write report artifacts, inspect `raw/`, or alter compare/report
summarization.

The report renderer is intended for run-log and comparison-note assembly. It
summarizes input paths, pack id/version, adapter/model/endpoint values, hardware
identity when available, user-supplied runtime/model/operating metadata when
available, external-agent model-call aggregate telemetry when optional logs are
present, including safe request-shape and finish-reason labels when harnesses
record them, repo-task outcome summaries when `repo_task` rows exist, row and
`ok` counts, and scoring pass/fail/unscored counts. Malformed
`run-metadata.json`
fails clearly because the report is being asked to interpret that artifact.
Malformed or unsafe model-call JSONL lines are counted as invalid and their
payloads are not echoed. Repo-task outcome summaries resolve patch artifact
paths only under the result directory and treat missing or unsafe patch paths as
unknown mutation state. Its compare-median section reuses the compare
summarization, prompt/cache warning, and prefill-parity helpers so the report
cannot silently disagree with `benchpack compare` on median values, cache rows,
warnings, or `prefill parity` status. It does not load adapters,
collect hardware, execute packs, read `raw/`, write result artifacts, mutate
result directories, or alter
the result schema. Compare remains independent of `run-metadata.json`.

## Registry Import Flow

`benchpack registry import --db <sqlite> <result-dir>...` is outside the
benchmark execution flow and outside report generation. It loads existing
result directories through the same `run.jsonl` loader used by compare/report,
then applies a stricter indexing validation over normalized row fields before
writing SQLite rows. Optional `hardware.json` and `run-metadata.json` are read
only when present; malformed optional metadata fails clearly because the
registry is being asked to index it. Hardware encoding and decoder-domain failures
are bounded `RegistryError` diagnostics, never silently treated as missing.
All imported integer storage fields must fit signed 64-bit SQLite integers;
token counts are nonnegative and repetitions are positive. Verifier exit codes
remain signed. Timing metrics must convert to finite floats without overflow.
These checks run for every input before opening or modifying the database.

The local registry is currently schema version `4`. The `runs` table stores one
row per canonical result directory path, import timestamp, row count,
`run.jsonl` SHA-256, compact JSON lists for pack ids/versions, adapters,
models, and endpoints, optional hardware/run-metadata JSON, and selected host,
runtime, model, and comparability-anchor metadata columns. Those anchors come
only from explicit `run-metadata.json` fields such as `comparison_mode`,
runtime options, model artifact repo/file/revision/checksum, quantization, host
repo commit, and operating-condition notes; the registry does not infer
artifact parity or cache parity from missing metadata. Schema version `4` adds
canonical `host_identity` / `host_display` and `model_identity` /
`model_display` browse facets. Explicit `host.identity`, `host.display`,
`model.canonical_id`, and `model.display_name` metadata wins; otherwise the
importer derives host presentation from captured chip/model/memory data and
normalizes maintained historical model aliases to a base-model identity.
Quantization remains separate, and all original identifiers are retained. Raw
host columns are split by source: `host_hostname` and `host_platform` come from
`hardware.json`, while run-label and repo-commit host filters come from
`run-metadata.json`. The `result_rows` table stores one row per
measured `run.jsonl` record with normalized pack/case/repetition, adapter,
model plus canonical model identity/display, endpoint, `ok`, timing metrics,
token metrics, scoring state, repo-task
verifier status, and compact sort-keyed JSON re-encoding of the normalized row.
The `result_case_stats` table stores one row per run/pack-version/case with
row counts, ok counts, prompt-token coverage and median, cached-prompt-token
coverage and median, and prefill-TPS coverage and median. Re-importing the
same result directory updates the run row and replaces its child rows and case
stats.

Schema version `3` added `agent_wrap_runs`, a normalized operator-curated table
for hard one-shot Django/Electron wrapping rows that do not naturally arrive as
ordinary `run.jsonl` benchpack results. Each row has a stable label plus
explicit target, model, harness, provider, thinking/effort, wall-clock timing,
diff size, verification, smoke result, artifact path, legacy-artifact flag, and
notes columns. The import path is idempotent by label and stores the compact raw
row JSON for auditability. Re-import also prunes rows from the same
`dataset_source` when their labels are absent from the current curated file, so
the table converges to the maintained dataset instead of accumulating stale
rows. `generated_from` is required, nonblank, and has no surrounding whitespace.
It is the stable dataset ownership identity, not necessarily the input filename.
Reusing it intentionally replaces that source's label set, including when the
file moves. Different sources cannot take over an existing label; ownership
conflicts fail before schema setup or data changes. Legacy files must be given
an explicit source identity before import; previously unowned rows require
operator reconciliation rather than silent takeover.

Schema version `4` adds the same canonical model identity/display and separate
quantization facet to `agent_wrap_runs`, so quantized aliases such as Qwen3.8
Q4 and Q8 browse under one base model without losing their distinct raw ids.
For mixed-model result directories, canonicalization stays row-local and the
run-level canonical model fields remain absent unless all rows resolve to one
base model. `_ensure_schema` rejects future registry versions before issuing
DDL or backfill writes, preventing an older client from downgrading schema
markers. Identity backfills have a separate persisted `identity_version`: a missing
or older revision recomputes all identities atomically with schema setup;
current imports do not rewrite historical identity rows. A client whose identity
revision is older than the stored one refuses to write, like a future schema. Increment the identity
revision whenever normalization rules change.

The importer writes only the configured SQLite database. It does not execute
packs, load adapters, start runtimes, collect hardware, contact endpoints, read
`raw/`, inspect workspace/task/patch/verify/model-call artifacts, write result
artifacts, mutate result directories, generate reports, perform SSH, or create
public submission bundles.

`benchpack registry report --db <sqlite>` is a read-only report path over that
SQLite snapshot. It reconstructs `ResultRun` inputs from `result_rows.raw_json`
and the stored `runs.hardware_json` / `runs.run_metadata_json` columns, then
passes them through the same report and compare summarization helpers used by
directory-backed `benchpack report`. This keeps median, cache-warning, and
`prefill parity` semantics aligned without requiring the original result
directories to exist. Optional `--run-id` and `--label` selectors only choose
which imported runs to render; they do not mutate the database or source
artifacts. Since the registry does not store patch bytes or model-call log
contents, registry-backed reports omit external-agent model-call summaries and
show repo-task patch byte counts as unknown unless a normal directory-backed
report is used.

`benchpack registry site --db <sqlite> --out <site-dir>` is the first static
view over a local registry snapshot. It uses the same indexed compact rows as
registry-backed reports, writes `index.html`, `report.md`, and
`snapshot.json`, and can use the same optional `--run-id` or `--label`
selectors. The generated `index.html` contains local run tables, a comparison
matrix with per-run/per-case median latency, throughput, token, and scoring
fields, case-metric coverage tables, an `agent_wrap_runs` table when curated
one-shot rows have been imported, browser-side filters over the generated table
rows, URL-query synchronization for shareable filtered views, explicit
one-shot outcome badges/summaries, responsive full-width table containers, and
a table-aware filter scope that clears and disables facets unavailable to the
selected dataset (notably host/runtime/pack for curated agent-wrap rows), plus
a cross-dataset conflict resolver for the all-tables view where the most
recently selected benchpack-only or agent-only facet clears the other facet
group. Selecting `All` for one facet resolves any remaining conflict in favor
of the opposing active group. URL loading considers only accepted final
control values, so stale or duplicate parameters cannot preserve an impossible
intersection, plus
a link to the raw Markdown report; `report.md` is produced by the existing
report renderer without duplicating its contents below the rendered tables.
`snapshot.json` is a
machine-readable static export of the same compact run, comparison, and
case-metric data for local review tooling, plus `agent_wrap_runs` for the
curated one-shot comparison table; nested comparison and case-metric rows carry
`run_id` for unambiguous joins back to `runs`, and case-metric rows include
compact host/runtime/model fields for static filtering. The snapshot includes
canonical identity/display fields alongside raw provenance. The site
export does not require source result directories, read raw/workspace/task/
verify artifacts, inspect patch or model-call files, mutate the database, or
contact endpoints. Existing output paths are refused unless `--force` is
explicit. Output cannot overlap the database or any indexed result root,
including filesystem aliases, and symlink output is rejected. Export stages
all files beside the destination and publishes by rename with a recoverable
backup; rollback failures report its path. Cleanup cannot mask recovery errors.
Relative agent-wrap provenance paths are interpreted from the current working
directory. Source paths may be absent, but existing paths must be accessible
for identity checks; uncheckable source paths fail closed before publication.

`benchpack registry duplicates --db <sqlite>` is a read-only registry inspection
view over the registry-stored `runs.run_jsonl_sha256` values. It reports groups of
distinct imported result-directory identities whose `run.jsonl` artifacts are
byte-identical. This gives local operators a first duplicate-review aid before
hosted upload/review exists, without changing import idempotency, deleting
rows, or treating different `run.jsonl` contents as duplicates.

`benchpack registry query --db <sqlite>` is the first machine-readable local
query surface over normalized registry rows. It reads schema version `4` in
SQLite query-only mode and returns a JSON array of compact row objects selected
by optional run id or label plus exact indexed filters for pack, case, adapter,
model, host label, runtime name, model quantization, adapter `ok` state, and
deterministic scoring pass state. It uses only `runs` and `result_rows` columns,
so it does not require source result directories, read artifact files, mutate
the database, or contact endpoints. This is a local query aid, not hosted API
infrastructure or upload/review policy.

`benchpack registry agent-wrap import --db <sqlite>
data/agent-wrap-oneshot-results.json` imports curated one-shot agent-wrap rows
into `agent_wrap_runs`. `benchpack registry agent-wrap query --db <sqlite>`
reads the same table with exact filters for status, harness, provider, model,
thinking level, and limit. These commands do not inspect target workspaces,
contact providers, or read generated raw logs; they only normalize and query
curated comparison metadata.

Agent dataset admission uses a no-follow, nonblocking regular-file descriptor
and bounds both declared size and actual bytes before JSON decoding. A JSON
object-pairs hook refuses duplicate members at every depth; row-count and row
validation finish before opening the registry for writes.

Every registry entry point explicitly closes its owned SQLite connection after
its transaction exits, including on BaseException; helpers borrow connections
without closing them. Multi-query reads start an explicit query-only read
transaction. Run-id/label selections and site/query row retrieval use batches
within the connection's public SQLite variable limit, reserving parameters for
filters and limits. Deduplication and global ordering are restored across
batches; query limits apply to the final combined result. All batches and site
tables share the same read snapshot.

`benchpack registry bundle create --out <bundle-dir> <result-dir>...` is a
separate export path over existing result directories, not over the SQLite
database. It copies only compact report-facing files into a new directory:
`run.jsonl`, optional `hardware.json`, optional `run-metadata.json`, referenced
patch diffs, and safe model-call JSONL logs when every non-empty line matches
the allowlisted telemetry shape. Raw payloads, workspaces, normal task logs,
verifier artifacts, and unsafe model-call logs are omitted by default; file
omissions include hashes and byte counts when the omitted artifact is an
existing regular file below the source result directory. Included files are copied
once into private staging, then scanned and hashed there; per-run row counts and
run digests and artifact references also come from that staged snapshot.
Included model-call logs are rechecked against the telemetry allowlist after
copying. Bundle manifests store
bundle-relative paths and source directory names, not canonical local absolute
paths. Bundle output paths must be disjoint from source result directories so
`--force` cannot delete source evidence. An owned sibling staging directory is
validated before publication; forced replacement uses a sibling backup and
restores it on publication failure, reporting its location if rollback fails.
Serialize bundle writers to the same destination. The shared publication lock
admits a single-link regular opened inode and checks its stable name after flock.
Release attempts both unlock and close; cleanup errors cannot replace the body
failure, and release-only errors still fail after any completed publication.
`benchpack registry bundle validate
<bundle-dir>` verifies the manifest, file hashes, row and metadata shape,
absence of unlisted files, unique run directories and file paths, per-run file
ownership and mandatory roles, matching row counts and run digests, UTF-8 decodability for
copied compact artifacts, and a conservative secret scan entirely offline.
Authenticated upload review, deeper secret scanning, object storage for large
artifacts, and comparison-explorer views remain later components.

`benchpack registry bundle import --db <sqlite> <bundle-dir>...` is the local
offline ingestion path for received compact bundles. It validates every bundle
with the same manifest, file-hash, role/path, row, optional metadata, unlisted
file, UTF-8, and conservative secret-scan checks before opening SQLite. When
all inputs validate, it imports the bundled `runs/run-NNN-<label>/` directories
through the same registry indexing path used for source result directories.
Validation admits at most 100 runs, 100,000 records and 64 MiB of actual
`run.jsonl` bytes (including blank lines) cumulatively, shared across all bundles
in one import. Remaining allowances constrain the streaming loader before
retaining another run; per-run limits still apply and digests remain streamed.
Every listed bundle file (patches, model-call logs, metadata and `run.jsonl`) is
size-checked before hashing or secret scanning: at most 64 MiB per file and
256 MiB of listed files per import, plus a 16 MiB manifest cap.
Split larger bundles/import invocations. Admission failure leaves SQLite untouched.
The imported registry label comes from the bundle manifest's original run
label; the idempotency key remains the bundled compact run directory path. The
command does not mutate bundle contents, require source result directories,
read omitted raw/workspace/task/verify artifacts, contact endpoints, or create
hosted review state.

The preferred hosted registry architecture is a Django service in this
repository, not the static export alone. The hosted service should ingest only
compact bundles or operator-curated compact data, validate them before import,
store pending submissions in quarantine/review state, and publish only approved
compact run and row data through server-rendered pages and read-only JSON APIs.
Start with SQLite for hosted app state, using a persistent server-side database
file outside destructive source sync paths. Reusable deployment logic belongs in
`ops-library`; private host configuration, secrets, and staging playbooks belong
in `ops-control`. The static site export remains a local/offline review and
fallback publication path.

## Operational Helper Flow

`scripts/benchpack-tmux-matrix` is an operator convenience wrapper, not a new
runner component. It assembles existing `uv run benchpack run ...` invocations
for a pack matrix, injects the same user-supplied `--run-metadata` file into
each command, optionally passes through the `--openai-api-key-env` environment
variable name for authenticated `openai-chat` endpoints, and optionally starts
one tmux session with deterministic pack windows. It does not read token
values. The tmux windows are gated so the benchmark commands run sequentially
instead of contending for one local runtime. Failures are propagated through a
tmux session environment marker so already-created downstream windows wake up
and report that they were skipped rather than waiting indefinitely. Its dry-run
path prints the assembled `benchpack run` and tmux commands without launching
tmux or contacting an endpoint.

The helper's default pack list remains the standard four-pack matrix. Named
pack sets are explicit operator shortcuts, currently including
`--pack-set coding-tasks` for `patch-from-failure`, `python-regression-fix`,
and `django-dashboard-regression-fix`, and
`--pack-set coding-tasks-external-agent` for the three explicit external-agent
variants of those workloads. The external-agent set is a separate opt-in path;
it does not change the default four-pack matrix or the fenced-patch
`coding-tasks` expansion. In launch mode, that external-agent set requires
`BENCHPACK_EXTERNAL_AGENT_ARGV` in the helper process environment and injects
that value into the tmux windows because an already-running tmux server may not
inherit newly exported environment variables. Dry runs name the requirement but
do not print the value. Named pack sets cannot be combined with positional
custom packs.

The helper preserves the existing execution boundary: `benchpack run` still
loads packs, adapters, hardware metadata, run metadata, and result writers.
The helper does not probe runtimes, discover model paths, inspect servers,
write results directly, read generated payloads, run compare/report, or change
adapter, result, pack, compare, or report semantics. It also does not pass
`--force` unless the operator explicitly requests that flag. In launch mode it
checks that the supplied metadata file exists before creating tmux windows.

## Spec And Log Management

The repository should use lightweight, reviewable text files rather than a heavy
project-management system:

- `docs/specification.md` is the current contract.
- `docs/decisions.md` records durable architectural decisions.
- `docs/spec-log.md` records dated spec changes and open questions.
- `docs/run-log.md` records curated benchmark runs with links to result folders.
- `results/*` is generated and ignored by default, except for the tracked
  `results/.gitkeep`. Curated `summary.md`, `hardware.json`, small
  `run-metadata.json`, and small `run.jsonl` files under `results/` may be
  committed only when intentionally force-added for a run-log entry.

This keeps the spec close to the code while avoiding generated-result churn in
normal commits.


### Verifier timeout cleanup

Verifier stdout/stderr are drained through fixed-size pipe chunks and a bounded
queue into owned logs, with 8 MiB per-stream and 12 MiB combined disk ceilings.
Overflow stops the owned process group and records `output_limit: true`, a null
exit code and failed scoring. Internal diagnostics
retain at most the final 64 KiB per stream, decoded as UTF-8 with replacement
for incomplete or invalid sequences.
On POSIX, each verifier starts in a new session/process group. The runner waits
for the leader and any remaining group members within the same timeout budget,
including descendants that outlive their parent. Budget expiry sends SIGTERM to
that original group, waits at most 0.5 seconds, then sends SIGKILL even if the
leader has exited. The immediate process is reaped with a bounded wait.
Interrupts and other wait exceptions also stop and reap the isolated verifier
before propagating. Timeout scoring remains failed with a null exit code and
timeout artifacts; admitted log bytes are retained on timeout and nonzero exit,
including output the verifier writes during the SIGTERM grace period (drained
for at most another 0.5 seconds within the log ceilings). Once the leader and
its group are gone, the runner waits at most 1 second more for pipe EOF: a
descendant that escaped the group (for example via `setsid`) and still holds
the pipes no longer turns a finished verifier into a timeout. Supplemental
verifier JSON is republished with the previous file's permissions, or the
process umask for a new file.
On non-POSIX platforms, the same bounded terminate/kill policy applies only to
the immediate verifier; descendant cleanup is not supported. Descendants that
explicitly escape a POSIX process group are outside this cleanup guarantee.


### Patch artifact fidelity

Regular UTF-8 file diffs preserve LF/CRLF bytes and final-newline state using
standard no-newline markers. Git mode headers capture changes between regular
non-executable (100644) and executable (100755) files, including additions and
deletions. Executability follows the owner execute bit, as in Git. Other
permission bits, ownership, timestamps and empty directories are not captured.
Symlink diffs preserve the literal target (without following or normalizing it)
and Git symlink mode (120000), including additions, deletions, target changes,
and transitions to or from regular files. Mixed symlink and regular-file patches
replay through `git apply` and the fenced-patch executor. Binary files remain
descriptive markers rather than replayable patches.

## Ollama generate completion

A nonstreaming `ollama-generate` response is a completed generation only when
it decodes to an object with `done: true`, a string `response` and no `error`
key. A completed empty string is a valid answer. The native metrics
(`total_duration`, `load_duration`, `prompt_eval_count`, `prompt_eval_duration`,
`eval_count`, `eval_duration`) are integers between 0 and `2**53 - 1` or
null/absent (booleans are rejected); null metrics are treated as absent. The
entire contract is validated before output or metrics are extracted. Any
other 200 response (non-object JSON, undecodable or non-JSON bodies such as
HTML, backend errors, `done` false or missing, wrong-typed text or metrics) and
every HTTP error status return a failed result with empty scoring output and
unset token, timing and backend metrics, without interrupting later cases.
Decoded payloads, including partial text, remain in the raw response artifact;
undecodable responses retain their text there.

## OpenAI-compatible nonstream completion

The core OpenAI and Ollama decoders use a shared `object_pairs_hook` to refuse
duplicate decoded names recursively, including unused extensions. SSE event
decoding uses the same hook. Admission precedes normalized payload publication
and extraction: duplicate-member failures retain at most 2000 characters of raw
text, use fixed diagnostics and expose no output/token/rate/TTFT credit. Valid
earlier streamed text remains raw diagnostics only; wall time is still measured.

Successful nonstream responses must decode to an object without an `error` key
and contain a nonempty `choices` array. Each choice must be an object with an
object `message` and explicit string or null `content`; the first choice is
used for scoring. Empty strings and null content are valid empty completions.
Usage may be absent or null; otherwise it must be an object whose optional
`prompt_tokens`, `completion_tokens`, and `total_tokens` are integers between 0 and `2**53 - 1`
(the interoperable JSON integer range) or null (booleans are rejected). Validate the entire contract before extracting
output or usage. Malformed envelopes, undecodable JSON and backend-error success
responses return a failed result with empty scoring output and unset token
metrics, without interrupting later cases. Decoded payloads remain in the raw
response artifact; undecodable responses retain their text there.

## OpenAI-compatible streaming completion

The text streaming adapter requires an SSE `data: [DONE]` marker; EOF alone
is a failed response, even after a finish-reason chunk. Usage-only events
before the marker are retained. JSON events must be objects with an optional
choices array containing at most one object, object deltas, and string or null
content. Bind each choice to exact integer index 0; a missing singleton index is
treated as 0 for local-server compatibility. Reject explicit bool/float/string/
null or nonzero indices and multiple choices (including duplicate 0) before
retaining delta text or usage. Identity errors use the existing failed event
path with empty scoring output and unset token/rate/TTFT metrics; earlier valid
text remains raw diagnostics only. Explicit null choices or deltas are rejected. Optional
usage is an object with nonnegative integer token counts. Structured error
events and malformed shapes fail that case without interrupting later cases.
Failed output is empty for scoring; assembled partial text, chunks and the
invalid/error payload (up to 2000 characters for undecodable JSON) remain in the raw response for diagnostics.

### Core HTTP client retirement

Ollama and both OpenAI paths attempt `Client.close()` exactly once in their
request scope's `finally`. Ordinary cleanup exceptions cannot replace a pending
exception or a controlled transport/HTTP/parse/incomplete-stream result. Stream
completion is checked before assigning a cleanup-only failure. An otherwise
valid completion with failed cleanup returns `ok=false`, fixed `client cleanup
error`, empty output and unset tokens/backend/rate/TTFT metrics; wall time and
raw evidence remain. Cancellation/system-exit exceptions are not swallowed.
The reporter can record the failed case and proceed to the next one; no retry
is introduced.

### Reporter persistence failures

Each RunReporter exclusively owns its run.jsonl file: callers must serialize
record calls and must not share the output with other writers. Records are
serialized before I/O and added to the in-memory summary after a complete
unbuffered append, file sync and successful descriptor cleanup. The first
receipt for an opened file identity also requires a directory sync. Each
append checks the name against the opened identity before acknowledgement.
Later appends check the opened descriptor against the acknowledged identity
before writing and summaries check the name against it before publication.
Serialization/open/write failures propagate to the caller. A write or stream
wrapper failure restores and syncs the previous length on the still-open
descriptor before the reporter can accept retries. An append sync failure
retains the complete visible row with uncertain durability. A failed rollback,
sync or descriptor cleanup after a complete append disables further appends
and summaries on that reporter.

### Failed workspace preparation

Repo-task copies are built in an exclusively allocated sibling staging directory.
Only after copying succeeds does the preparer reserve the deterministic destination
with exclusive directory creation and rename the complete copy into it on the
supported POSIX platforms (macOS/Linux). Existing
entries (including dangling symlinks), or entries created during copying, are
refused. Serialize publication and do not rename run-output directories during it.
Copy failures leave the final path absent, so the same repetition can be retried.
Failures retain staging and report its path rather than recursively deleting it;
a failed rename also retains the empty destination reservation for inspection.

### Hardware evidence publication

The CLI encodes collected hardware with the shared strict encoder right after
`collect_hardware()`, so nonfinite telemetry fails before output creation or
model calls. The reporter serializes `hardware.json` with `allow_nan=False`
again before creating an exclusive sibling UTF-8 temporary file, then atomically replaces the final
artifact after closing that file. Serialization, write, or replacement failure
preserves any previous complete hardware artifact (or leaves the final path
absent) and leaves completed `run.jsonl` records unchanged. Only a temporary
file created by this call is removed on failure. Existing file permissions are
retained and new files honor the process umask. Atomic visibility does not
guarantee durability after power loss.

### Verifier JSON ownership

The verifier owns supplemental JSON until it exits. The runner then reads at
most 1 MiB through the safe-files descriptor boundary, normalizes refused input
to a supplemental error category, and owns atomic publication of the final
`exit_code` and `passed` fields. A failed publication preserves the old document.

The verifier owner drains bounded pipe chunks to log files and owns process-group
termination on timeout or output overflow. Workspace preparation uses one shared
entry/byte allowance for its two generations; preflight precedes output creation
and descriptor-bound copying enforces actual work through publication/baseline.

Pack loading carries one byte allowance through manifest, scoring schema, prompt
and text-fixture assembly. Each read uses the safe-files regular-descriptor
boundary before UTF-8/TOML/JSON materialization. Schema object-pair admission
rejects duplicate members before schema scoring is constructed.

### Opened task boundaries and report admission

Harness helpers and runner-owned task/context publication share the no-follow
opened-directory primitives in `safe_files.py`. Each walk starts at a trusted
base (the workspace root's parent, the run output directory, or the directory
above the context file's parent) that is opened normally, so symlinked system ancestors keep
working; only components below the base refuse links. Workspace text reads keep one
regular-file descriptor through byte admission and decoding; writes stage an
exclusive sibling before replacement. Task logs fail explicitly if only one
stream publishes. External context serialization precedes filesystem effects.
The external executor owns process-group cleanup and stream closure on every
exceptional exit, including interrupts. `report.load_report_runs` deduplicates
input file identities and supplies remaining report-wide byte/record allowances
to the existing bounded comparison reader. The collection reader translates
descriptor-open and read errors to `CompareError` and closes each acquired
descriptor, including those for duplicate inputs.

## Result evidence and publication integrity

Comparison summaries retain prompt/cache homogeneity alongside coverage and finite
medians. After grouping, the shared summary builder checks the run count times
the distinct case-key count against a limit of 100,000 rows before allocating
summaries. Directory and SQLite-backed reports use the same summary builder and
conservative parity helper. This requires no result schema or registry migration.

Result ingestion reuses `safe_files.open_contained_regular` for final-file
admission and recursive unique-member decoding. The JSONL reader checks that
the opened file stayed stable and that the byte count matches its initial size
before returning records and a digest. Agent-wrap imports apply the same
descriptor checks to the dataset before decoding. Registry import completes
input validation before opening a database for mutation.

Contained traversal transfers ownership to the child before closing its
parent. A directory close failure retires any still-owned descriptor once,
including an opened result file that cannot be returned. A secondary close
failure leaves the original error primary.

Reporter writes re-admit the original output-directory identity across harness
execution. JSONL appends use single-link no-follow regular descriptors with
synced rollback on the owned descriptor for write failures and a sync before
acknowledgement. Sidecar and summary publication reuse
`safe_files.atomic_write_at` within the admitted directory, keeping prior bytes
and modes on pre-replacement failure. The helper fsyncs the file before replace
and the directory after replace. `PublishedDurabilityError` identifies complete
visible bytes whose directory durability is uncertain; callers retain evidence
and output-directory ownership and never claim that the workspace is unchanged.
Context/task wrappers preserve this distinction in their domain errors.
An unsuccessful append rollback or a sync or descriptor close failure after a
complete append preserves the error, attaches a bounded recovery note, and disables
append and summary operations on that reporter. Metadata admission recursively
validates unambiguous finite JSON and normalizes extension objects before
filesystem effects.

## Bounded evidence ownership

The scorer's recursive object-pairs hook refuses duplicate output members before
validation. Shared bounded representations render values and escaped property
paths, and a final 1024-byte UTF-8 ceiling bounds every error without changing raw
evidence or the scoring verdict.

Hardware probes use nonblocking bounded pipe reads and POSIX process groups.
Each probe runs with `LC_ALL=C` for stable parser labels. The invoking process
keeps its locale.
Every exit retires the group, reaps the leader and closes owned streams; setup
failures also enter cleanup. Cleanup has a 0.25-second reap allowance. All
metadata commands receive remaining time from one 10-second monotonic deadline;
resource sampling uses 5 seconds. Output above 64 KiB across both pipes is
unavailable. Descendants that escape the owned session are outside this contract.

`load_result_runs` opens each run file once, deduplicates its descriptor identity,
and passes remaining cumulative bytes/records into the shared stream parser.
Compare and report use this admission path (100 runs, 64 MiB, 100,000 records).
Before grouping, summaries reject mixed adapter/model identities and multiple
versions of one pack. Registry imports still preserve mixed row identities,
but report/site rendering refuses those inputs before publication. Only completed rows supply metrics and cache coverage;
all rows still supply outcome counts. One shared metric-domain predicate and
one bounded aggregate warning keep the two renderers consistent. See the
[specification](specification.md#comparison-metric-and-input-admission).

The product-offer pack-local scorer owns candidate process-group lifecycle and
bounded pipe capture, and uses psutil for group RSS evidence (see pack README).

The pack-local product-offer scorer syncs staged curve and result bytes,
publishes and syncs the immutable curve entry, then atomically replaces the
result JSON and syncs the output directory again. It retains the installed
curve if publication raises, since a reader may already hold the new reference.
The reference is relative to the result JSON directory. Outer normalization
preserves both current relative and legacy absolute references.

Contained evidence reads and copies share `require_stable_file`: descriptor
identity, size and nanosecond mtime/ctime are fenced after reading, before
returning bytes or accepting a digest. JSONL uses the same fence. Unlink-only
ctime changes permit complete old-generation reads during atomic replacement.
Unstable copies remove their owned destination and abort bundle publication.

Compare and report loaders open `run.jsonl` relative to an admitted
directory descriptor and retain its device and inode on `ResultRun`. Report
sidecar reads check a reopened directory descriptor against that identity,
then read a regular file relative to it. Relabeling a run preserves its
directory identity.

Registry admission opens JSONL and both optional sidecars relative to one
admitted directory descriptor before parsing. It keeps all descriptors until
file/directory generation fences pass, then carries normalized hardware and
runtime snapshots on `ResultRun`. `_import_run` consumes only those snapshots
and the captured canonical source path. Source I/O is complete before SQLite
mutation, including bundle-import runs; no schema migration is needed.

The direct-edit and Pi wrappers encode all replacements before mutation, stage
complete bytes, and publish relative to held no-follow parent descriptors. They
refuse symlinks, hardlinked targets and changed source generations. Publication
failure rolls back owned replacements; rollback failure is reported explicitly.
Executable permissions survive. The local model-call example uses the same
workspace publication boundary (its fixed output file may be new). Serialize
writers: generation checks are not isolation from hostile same-user processes.

The example HTTP clients share `example_http`: public HTTPConnection/socket
APIs own one connection, bounded reads and deadline retirement; no redirects.
A process-wide four-slot admission guard bounds daemon system-resolver jobs
without a waiting queue. The running resolver releases its slot, even after its
caller has expired. Only the caller can create sockets or send HTTP bytes.
Public socket and SSL APIs apply the same remaining deadline to every address
attempt and TLS handshake before the response timer owns header/body retirement.
Retirement independently cancels/joins the timer (100 ms limit), shuts down held
sockets and closes the response, connection and sockets. Retain sockets detached
by HTTPConnection so a response-close failure cannot skip their retirement.
Preserve primary exception identity with fixed secondary notes and stderr warning;
cleanup-only failures refuse success. Resolver-start interruption transfers or
cancels admission before any late worker may enter libc resolution.

Example telemetry destinations retain directory descriptors and the admitted
leaf generation for the whole external call; publication uses a private sibling
stage and atomic replacement. Default diagnostics contain no raw remote bodies.

Example context and Pi workspace readers reuse opened regular-file admission
and generation fences. Pi previews stream data separately from retained context,
with aggregate data/editable budgets enforced before external execution.

The Codex and Pi examples share a bounded selector-based POSIX transport. It owns
stdin delivery, output acquisition, non-reaping exit observation and process-group
retirement; Pi prompt staging belongs to the enclosing resource scope. The
cleanup scope precedes launch. Main-thread signal handlers record cancellation
before acquisition and settle it only at owned checkpoints, including after
Popen returns; cleanup retains control through reaping and restores the caller
signal dispositions. Partial handler setup fails before any launch. Group-signal
permission failures require bounded complete, stable zombie-only membership
observations including the pinned leader; absent groups are already retired.
Denied inspection or exhausted admission leaves retirement unconfirmed. The
transport attempts TERM, grace, KILL and reap independently, keeps the first
failure with fixed secondary diagnostics, and never retries group signals after
reaping. Cleanup uncertainty prevents a completed result, while independent
stream closure and handler restoration preserve any primary failure.

## Deterministic reference artifact ownership

The reference external-agent example shares the bounded context reader and
duplicate-member control JSON parser with the model/CLI examples. Exact integer
version/repetition checks run before writes. `example_io.replace_example_files`
extends the existing workspace replacement path across the workspace marker and
output telemetry roots: admit held no-follow parents and regular single-link
targets, stage both encoded artifacts, then replace with owned rollback. New
leaves are 0600 and existing modes survive. Rollback failure retains original
backups and is reported explicitly; this is not a crash-atomic multi-file commit.

Example edit publication syncs every staged file before replacement and each
distinct held parent directory after all replacements. Compensation syncs the
parents of published targets as well. A directory-sync failure after complete
publication reports `edits published; directory durability uncertain` and retains
the complete visible new files; an interrupt or exit during that acknowledgement
keeps its identity and carries the same fixed note. A rollback directory-sync
failure reports `rollback directory durability uncertain`, retaining the original
publication failure as the cause; an interrupt or exit during that sync carries
the full rollback outcome as a note. Inspect visible files and retained backups before any
manual retry; never automatically reapply or undo an uncertain publication.

Owned temporary cleanup attempts every remaining unlink and descriptor/stream
close. Cleanup I/O errors cannot replace a staging/publication error, uncertain
durability outcome, `KeyboardInterrupt` or `SystemExit`; fixed secondary notes
preserve the primary exception and cause. Cleanup failures also write fixed
`example cleanup warning` lines to stderr, because example agents report only the
primary message; a note already attached to the unwinding exception is not
repeated. After a successful edit, even inside a caller's unrelated
`except` block, that warning reports possible `.benchpack-example-*.tmp` residue
separately and leaves the applied-edit verdict unchanged. A failure to identify a
held directory during acknowledgement also reports uncertain durability. Inspect
these files before retrying; retained rollback backups are never discarded. Cleanup
diagnostics do not include filesystem error payloads or file contents.
