# Specification

## Goal

Build a small, reproducible benchmark runner for comparing local LLM runtimes
against real workloads.

The runner should support local laptops and small rented GPU hosts. Apple Silicon
is an important target, but the design must not assume unified memory, MLX, or
macOS-only tooling.

## Core Questions

- Runtime comparison: how do Ollama, Ollama MLX, direct `mlx-lm`, `llama.cpp`,
  and OpenAI-compatible servers compare on the same prompt?
- Hardware comparison: how do Apple Silicon machines compare with small CUDA
  hosts such as Hetzner GEX44-class GPUs?
- Workload comparison: does a runtime that is fast on a short prompt remain good
  for coding-agent traffic with large prompts, tool schemas, file contents, and
  failing test output?
- Workflow comparison: does a model/runtime pair complete a task, or does it
  drift, produce malformed tool calls, ignore instructions, or time out?

## Non-Goals

- Do not become a broad academic benchmark framework like HELM or lm-eval.
- Do not chase every public leaderboard task.
- Do not require a cloud account for basic local benchmarking.
- Do not require Apple Silicon, CUDA, or Ollama specifically.
- Do not judge model quality only by another model unless the benchmark explicitly
  declares that scoring mode.

## Benchmark Packs

Manifest `pack` values must be tables and `cases` values must be arrays of
tables. Inline prompts must be strings; empty strings remain valid. Shape and
prompt type errors raise `PackError` during loading before output preparation
or model calls.

Scoring schemas and run metadata must decode as UTF-8 JSON. Invalid encoding
and excessive decoder nesting raise `InvalidScoringSchemaError` and
`RunMetadataError`, respectively, with short categories and no document bytes.
Run metadata failures produce a concise CLI error before generation or reporting;
existing JSON object and field validation still applies.

Pack, case, fixture and fixture-reference identifiers and verifier environment
names must match their entire documented grammar; control characters and
trailing line breaks are rejected at manifest load time, before output creation.
See [ID Grammar](benchpack-format.md#id-grammar) for identifier characters and
[scoring modes](benchpack-format.md#modes) for environment names.

A benchmark pack is a versioned directory containing:

- `benchpack.toml`: metadata, prompt cases, runtime requirements, and scoring mode.
- `prompts/`: prompt templates or static request payloads.
- `fixtures/`: small source repos, repo snapshots, or generated context inputs.
- `verify/`: deterministic scoring scripts when the workload has a pass/fail result.
- `README.md`: human intent and expected interpretation.

Initial packs:

- `smoke-chat`: tiny single-turn endpoint check.
- `runtime-sweep`: fixed prompts at several context sizes for TTFT and throughput.
- `desktop-django-wrap`: first Phase 3 prompt-only coding-agent-shaped pack
  derived from the `desktop-django-starter` wrapping workflow. Version `0.1.5`
  asks for concise Django-in-Electron wrapping plans with prompt-file-backed
  static chat prompts, uses `defaults.stream = true`, `defaults.warmup = 0`,
  `defaults.repetitions = 1`, and `scoring.mode = "regex"`. The regex requires
  `DDS_WRAP_PLAN` on the first line followed by the fixed labels `Inspect:`,
  `Electron shell:`, `Django runtime:`, `Packaging:`, and `Verification:` in
  order. It includes a static synthetic context file fixture and a compact
  static synthetic Django repo snapshot fixture. Both cases reference both
  fixtures by id. The referenced file fixture is appended to the loaded case
  prompt with stable delimiters; the directory snapshot remains metadata-only
  and is not read into prompts. The runner does not execute fixtures, copy
  directories, mutate repositories, extract patches, create disposable
  worktrees, replay agent sessions, change adapter or result schemas, or run
  verifier scripts. It is not a repo-mutating wrapping task.
- `patch-from-failure`: first bundled measured repo-mutating `repo-task` pack.
  Version `0.1.0` has one tiny stdlib-only Python repo fixture and one
  `fix-greeting` measured case. The prompt asks the model to return only a
  fenced `diff` unified diff that fixes `greeter.py`; the runner copies the
  repo fixture into `workspace/fix-greeting/rep-001/`, applies the model patch
  inside that workspace, captures `patch/fix-greeting/rep-001.diff`, and runs a
  stdlib `verify-script` that requires `greet("Ada")` to return exactly
  `Hello, Ada!`. The pack sets `defaults.warmup = 0`,
  `defaults.repetitions = 1`, `defaults.stream = false`, and case-local
  `scoring.mode = "verify-script"`.
- `endpoint-python-correctness`: endpoint-only measured repo-mutating
  `repo-task` pack. Version `0.2.0` has one tiny stdlib-only inventory Python
  repo fixture and one `fix-inventory-aggregation` measured case. The prompt
  asks the model to return only one fenced `diff` block, preferring a unified
  diff that fixes `inventory.py` but allowing a full-file replacement block for
  `inventory.py` with explicit `*** Begin File: inventory.py` and
  `*** End File` markers. The runner copies the repo fixture into
  `workspace/fix-inventory-aggregation/rep-001/`, applies the model patch
  inside that workspace, captures
  `patch/fix-inventory-aggregation/rep-001.diff`, and runs a stdlib
  `verify-script` that checks SKU normalization, quantity summing, blank-SKU
  handling, input immutability, strict reorder threshold behavior, and a hidden
  edge dataset with numeric-string quantities. The pack sets
  `defaults.warmup = 0`, `defaults.repetitions = 1`,
  `defaults.stream = false`, and case-local
  `scoring.mode = "verify-script"`. It is the generic endpoint-only
  correctness signal and does not require `external-agent`.
- `patch-from-failure-external-agent`: explicit external-agent variant of the
  same workload. Version `0.1.1` uses the same fixture and verifier as
  `patch-from-failure`, but the prompt tells the external agent to edit the
  prepared workspace directly instead of returning a fenced patch. The measured
  case declares `harness = { id = "external-agent", timeout_s = 900 }`. It
  exists for opt-in agent-shaped evidence and does not change the default
  fenced-patch pack.
- `python-regression-fix`: second bundled measured repo-mutating `repo-task`
  pack. Version `0.1.0` has one small stdlib-only Python repo fixture and one
  `fix-task-summary` measured case. The prompt asks the model to return only a
  fenced `diff` unified diff that fixes `task_summary.py`; the runner copies
  the repo fixture into `workspace/fix-task-summary/rep-001/`, applies the
  model patch inside that workspace, captures
  `patch/fix-task-summary/rep-001.diff`, and runs a stdlib `verify-script`
  that checks task summary counts, missing-owner handling, input immutability,
  and overdue-title filtering and ordering. The pack sets
  `defaults.warmup = 0`, `defaults.repetitions = 1`,
  `defaults.stream = false`, and case-local
  `scoring.mode = "verify-script"`.
- `python-regression-fix-external-agent`: explicit external-agent variant of
  the same workload. Version `0.1.1` uses the same fixture and verifier as
  `python-regression-fix`, but the prompt tells the external agent to edit the
  prepared workspace directly instead of returning a fenced patch. The measured
  case declares `harness = { id = "external-agent", timeout_s = 900 }`. It is
  separate from the default fenced-patch pack.
- `django-dashboard-regression-fix`: bundled measured repo-mutating
  `repo-task` pack with a compact multi-file stdlib dashboard-shaped fixture.
  Version `0.1.0` has one `fix-dashboard-regressions` measured case. The
  prompt asks the model to return only a fenced `diff` unified diff that fixes
  project visibility, archived filtering, row formatting, deterministic
  sorting, and input immutability across `dashboard/permissions.py`,
  `dashboard/formatting.py`, and `dashboard/views.py`; the runner copies the
  repo fixture into `workspace/fix-dashboard-regressions/rep-001/`, applies the
  model patch inside that workspace, captures
  `patch/fix-dashboard-regressions/rep-001.diff`, and runs a stdlib
  `verify-script` with named deterministic checks. The pack sets
  `defaults.warmup = 0`, `defaults.repetitions = 1`,
  `defaults.stream = false`, and case-local
  `scoring.mode = "verify-script"`. It is a stronger bundled fenced-patch
  signal than the tiny patch smoke pack, not broad production coding-agent
  proof.
- `mini-project-completion`: opt-in bundled measured repo-mutating `repo-task`
  pack with a tiny stdlib Python notes CLI project fixture. Version `0.1.0`
  has one `complete-notes-cli` measured case. The prompt asks the model to
  return only a fenced `diff` unified diff that completes parsing, tag
  normalization, tag summaries, tag filtering, and CLI output across
  `notes/store.py` and `notes/cli.py`; the runner copies the repo fixture into
  `workspace/complete-notes-cli/rep-001/`, applies the model patch inside that
  workspace, captures `patch/complete-notes-cli/rep-001.diff`, and runs a
  stdlib `verify-script` with visible and hidden execution checks. The visible
  unittest suite must execute at least three tests, excluding whole-test skips.
  The suite receipt records executed tests and skip events. The verifier
  publishes its JSON receipt atomically after writing and closing a sibling
  temporary file. The pack
  sets `defaults.warmup = 0`, `defaults.repetitions = 1`,
  `defaults.stream = false`, and case-local
  `scoring.mode = "verify-script"`. It is the first small
  project-completion prototype and is not part of the default matrix.
- `product-offer-matching`: opt-in direct-edit external-agent `repo-task` pack
  over a PriceRunner-derived product-offer clustering fixture. Version `0.1.0`
  has two measured cases, `cluster-pricerunner-python` and
  `cluster-pricerunner-rust`. The Python case asks the agent to edit
  `clusterer.py` using only the Python standard library. The Rust case asks the
  agent to edit a single `clusterer.rs` that compiles with `rustc` and the Rust
  standard library only. Both cases declare
  `harness = { id = "external-agent", timeout_s = 3600 }`, copy the same repo
  fixture into a run-owned workspace, expose visible `data/train_offers.csv`,
  unlabeled `data/test_offers.csv`, and unlabeled `data/eval_pairs.csv`, keep
  hidden test cluster labels and eval-pair labels under `verify/`, capture the
  workspace patch, and run a deterministic `verify-script` that executes the
  generated clusterer. Before launch, the verifier requires unique fixture IDs,
  exact hidden-label coverage, and eval pair endpoints in the test offer set.
  Fixture admission failures report `fixture_errors`. Passing requires exact
  B-cubed F1 of at least `0.70` and exact pairwise cluster F1 of at least `0.20`.
  Public cluster metrics round to six decimal places. The verifier reports
  B-cubed and pairwise cluster metrics, an eval-pair precision/recall curve,
  the threshold with the highest exact F1 (higher threshold on ties), and
  average precision from `pair_scores.csv`, process RSS, offers per second,
  eval pairs per second, and a transparent combined score. The longer harness
  timeout supports local long-context Pi/Qwen runs that must prefill the
  real-data fixture preview. This pack is not part of the default matrix and
  does not use LLM-as-judge scoring. The [product-offer tooling guide](benchmarks/product-offer-matching/index.md#pilot-baseline-contracts)
  specifies the pilot baseline, signal analysis, scraper and standalone
  viewer behavior. The bundled
  `examples/external-agent/pi-agent.py` wrapper for this live lane runs Pi
  without file-system tools, embeds only bounded CSV previews, and applies only
  JSON full-file replacements for prompt-allowed paths.
- `django-dashboard-regression-fix-external-agent`: explicit external-agent
  variant of the same workload. Version `0.1.1` uses the same fixture and
  verifier as `django-dashboard-regression-fix`, but the prompt tells the
  external agent to edit the prepared workspace directly instead of returning a
  fenced patch. The measured case declares
  `harness = { id = "external-agent", timeout_s = 900 }`. It is separate from
  the default fenced-patch pack.
- `tool-json`: strict JSON and tool-call-shaped formatting checks. Version
  `0.1.0` has two non-streaming chat cases, `strict-object` and
  `tool-call-arguments`, that require raw JSON with no Markdown or prose and
  score with pack-local `json-schema` fixtures. It is endpoint-only formatting
  evidence and does not exercise native tool-call request or response fields.

The bundled `runtime-sweep` pack is versioned as `0.1.0` and contains
`short`, `medium`, and `long` chat cases with fixed inline prompts. It sets
`defaults.stream = true`, `defaults.warmup = 1`, `defaults.repetitions = 3`,
and `scoring.mode = "none"`. The pack is intended for repeated local runtime
measurement, not model-quality comparison.

## Repo-Task Contract

`repo-task` is the case kind for coding-agent-shaped workloads that must change
a repository and prove correctness with deterministic verification. The current
implementation is deliberately partial: the runner prepares disposable
workspaces for measured executions, parses an optional case-local public
`harness` selection for `repo-task` cases, runs the task phase through a narrow
internal executor boundary whose default CLI implementation applies model
output through a fenced unified-diff or explicit replacement-file contract, and
can explicitly route
`harness = { id = "external-agent" }` to a runner-owned subprocess argv with
an appended runner-owned JSON context file and optional case-local task timeout
support on that harness declaration, and exposes a deterministic optional
external-agent model-call JSONL artifact path through that context,
captures deterministic patch
artifacts from
prepared-baseline-vs-workspace directory snapshots, writes deterministic task stdout/stderr
log artifacts for that task phase, and executes `verify-script` scoring against
the prepared workspace with a manifest-configurable verifier timeout and a
fixed `300.0` second default when no timeout is declared. The effective
`verify-script` scoring table may also declare a verifier-only string-to-string
`environment` table, which is overlaid onto a copy of the runner environment for
the verifier subprocess. It does not support manifest task commands, repo-task
warmups, workspace cleanup/retention options, or task environments.
Measured repo-task
records include prepared workspace metadata, patch artifact paths, task log
artifact paths, verifier artifact paths, final repo-task verifier status, and
top-level `verify-script` scoring.

Preparation copies the published workspace generation into
`baseline/<case-id>/rep-NNN/` before any adapter or harness execution. Patch
capture compares that runner-owned baseline to the post-task workspace, never
the live fixture. Later fixture content, mode or deletion changes cannot become
model edits. The existing workspace source id/path still describe manifest
provenance; the retained baseline describes the actual prepared bytes/modes.
Harnesses may mutate only the workspace, never the baseline. A failed baseline
copy aborts preparation and reports retained workspace/baseline paths. Manually
constructed internal workspaces without a bound baseline cannot be captured.

Patch capture has fixed resource ceilings: 4 MiB per file/link, 32 MiB total input
across both trees (including unchanged files), 8 MiB UTF-8 emitted patch bytes,
10,000 entries per tree (including directories), 4,000 LF-delimited lines per
text input being diffed, and 16,000,000 total old-line × new-line pairs across
text diffs. Conservative line-pair admission bounds repetitive diff work rather
than relying on wall-clock time or platform speed. Input reads use a bounded
size even if a file grows after its size check. Exceeding any ceiling raises
`PatchError` before publishing a patch/result row; no partial patch is accepted
as evidence. Workspace and baseline remain available at reported paths. The limits
admit the largest shipped fixture and ordinary edits to its 3,028-line module;
large unchanged CSVs do not need text diffing. Fixture preparation has a
separate shared copy allowance described below; these are not OS disk quotas
for arbitrary model/harness writes.

`desktop-django-wrap` remains a prompt-only `chat` pack. Its `kind = "repo"`
directory fixture is validated as metadata but is not copied, executed,
injected into prompts, mutated, turned into a worktree, used for patch
extraction, or passed to a verifier. `tool-json` is also a prompt-only `chat`
pack, using deterministic JSON-schema scoring over adapter output text only.

An initial internal agent-session harness path now exists behind the same
repo-task executor boundary. It can be supplied only by runner-side code, such
as focused tests, and is not manifest or CLI selectable. Current CLI repo-task
runs continue to use the fenced model-output `diff`/`patch` executor by
default. The internal harness input includes the prepared workspace path, case
metadata, model output text, run output directory, measured repetition number,
deterministic task stdout/stderr log paths, and validated helpers for reading
and writing UTF-8 text below the prepared workspace, deleting workspace files,
listing workspace file and directory paths, and checking workspace file
existence. Future production harnesses may add pack metadata and
model/adapter/endpoint/default context as needed for harness-owned model calls.
Those inputs remain internal implementation details, not new manifest fields or
adapter request fields.

The internal harness path may inspect and mutate only the prepared workspace and
may write only the existing task stdout/stderr logs under the run output
directory. Harness workspace helpers reject unsafe relative paths, including
absolute paths and `..` escapes. `list_workspace_paths()` returns deterministic
sorted POSIX workspace-relative paths for regular files only, including files
created earlier in the same harness invocation. Symlinks to regular files are
listed only when their target resolves inside the prepared workspace.
`list_workspace_dirs()` returns deterministic sorted POSIX workspace-relative
directory paths, including nested directories and directories created earlier in
the same harness invocation, excluding the workspace root, files, and symlinks
including symlinks to directories.
`workspace_file_exists()` uses the same path boundary and returns true only for
existing regular files, including in-workspace symlinks to regular files;
missing paths and directories return false. `delete_workspace_file()` uses the
same path boundary, returns true after deleting an existing regular file or
in-workspace symlink-to-file workspace entry, returns false for missing paths
and directories, and leaves symlink targets intact when deleting a symlink
entry. Unsafe delete paths, including symlink escapes outside the prepared
workspace, and `OSError` delete failures are runner failures before task logs
are recorded. Failed helper reads, writes, unsafe existence checks, unsafe
deletes, or failed workspace file or directory listing are runner failures
before task logs are recorded. It must not mutate pack-owned fixtures, prompts,
verifier scripts, source docs, or other files under the pack. If a later
harness needs model calls, those calls are runner/harness concerns and must not
change the normal adapter request or result schemas by default. Task logs remain
`task/<case-id>/rep-NNN.stdout.log` and
`task/<case-id>/rep-NNN.stderr.log` unless a later result-schema slice changes
that deliberately. Patch capture still happens after task execution, so
`patch/<case-id>/rep-NNN.diff` represents the workspace after the
executor/harness phase. Verifier execution still happens after patch capture.
Runner failures, such as an unreadable workspace or unwritable task log, remain
distinct from task outcomes, such as a model or harness failing to produce a
useful change; this narrow implementation does not add task status fields to
express that distinction.

Public repo-task harness selection uses an explicit case-local table on
`repo-task` cases:

```toml
[[cases]]
id = "fix-repo"
kind = "repo-task"
harness = { id = "fenced-patch" }
```

`harness.id` names a runner-known public harness. `fenced-patch` routes to the
same fenced `diff`/`patch` executor used when `harness` is absent.
`external-agent` routes to the runner-side `ExternalProcessHarness` subprocess
path when the runner has configured a subprocess argv through
`BENCHPACK_EXTERNAL_AGENT_ARGV`. Harness selection must not be inferred from
model names, adapters, endpoints, fixture shape, verifier choice, host
environment, or pack id. Absence of the field does not infer an external
harness; the compatibility default remains the current fenced executor.

The loader rejects `harness` on non-`repo-task` cases, unknown ids, missing or
non-string `id` values, non-table `harness` values, and unexpected extra keys.
The supported keys are currently `id` and optional `timeout_s`. When present,
`harness.timeout_s` must be a finite positive TOML integer or float no greater
than 2,147,483 seconds and bounds the selected task harness/executor phase.
NaN, infinities, oversized values, booleans, strings, zero, negative values,
arrays, and tables are rejected. The same numeric bounds apply to
`scoring.timeout_s`, which controls the separate verifier phase. `harness.timeout_s` is enforced for the subprocess-backed
fenced-patch and external-agent executors. For `fenced-patch`, unified diff
preflight first tries `git apply --check --recount` so otherwise valid model
diffs with inaccurate hunk line counts can be applied as complete hunks rather
than partially counted edits; if recount preflight rejects the diff, the runner
falls back to the standard `git apply --check` path for compatibility. The
actual apply command matches the successful preflight mode. The timeout budget
is applied independently to each subprocess call. A timeout during
`git apply --check` is a task outcome: the workspace is known unchanged, task
stderr records the timeout, patch capture still runs, and verifier execution
still follows patch capture. A timeout during the actual `git apply` after
successful preflight is a runner failure because the workspace may be partially
changed. For `external-agent`, a timeout is a task outcome when the runner
stops the external subprocess process group and task logs can be written.
Runner-side internal agent-session harness callables cannot be combined with
`task_timeout_s`,
because Python cannot safely preempt arbitrary in-process code.

Public harness selection and task timeout support do not change adapter request
or adapter result schemas, existing raw request/response paths, existing
`run.jsonl` row shapes, or existing task log paths. Normal adapter
request/result schemas remain unchanged by default. If a future external
harness owns model calls, those calls are runner/harness concerns, not normal
adapter request fields. Task logs remain
`task/<case-id>/rep-NNN.stdout.log` and
`task/<case-id>/rep-NNN.stderr.log`. External harnesses may mutate only the
prepared workspace and write only allowed run-output artifacts. Pack-owned
fixtures, prompts, verifier scripts, source docs, and raw model artifacts
remain immutable or runner-owned as currently documented. Task environment
configuration, workspace retention, richer status/reporting, pack-level
harness defaults, repo-task warmups, and full production external coding-agent
integration remain explicit future slices. Patch capture still reflects the
post-task workspace, verifier execution still runs after patch capture, and
this narrow public selection adds no new `run.jsonl` row fields.

The first public external subprocess harness uses this manifest shape:

```toml
[[cases]]
id = "fix-repo"
kind = "repo-task"
harness = { id = "external-agent", timeout_s = 120 }
```

The subprocess argv is runner-owned, not manifest-owned. When any loaded case
uses `harness.id = "external-agent"`, `benchpack run` requires
`BENCHPACK_EXTERNAL_AGENT_ARGV` before it creates the run output directory or
makes adapter calls. The value must be a JSON array of non-empty strings without
NUL bytes, for example:

```sh
BENCHPACK_EXTERNAL_AGENT_ARGV='["/path/to/fake-agent.py"]'
```

The runner does not use shell parsing and does not accept a plain command
string. It appends `--workspace <prepared-workspace>`, `--case <case-id>`,
`--output-dir <run-output-dir>`, `--repetition <N>`, and
`--context <run-output-dir>/task/<case-id>/rep-NNN.context.json` to that argv,
runs the process without a shell in the prepared workspace, captures
stdout/stderr into the existing task logs, then captures the workspace patch
and runs any verifier. When `harness.timeout_s` is set, the external subprocess
runs in a POSIX process group/session so the runner can terminate the process
tree on timeout, wait a short bounded grace period, and escalate to a kill
signal if needed before writing timeout task logs. The normal adapter call
still happens before the repo-task task phase in this slice. The context also
names an optional harness-owned model-call log path at
`task/<case-id>/rep-NNN.model-calls.jsonl`; the runner still does not require
or pre-create that artifact, and it remains outside `run.jsonl`, but
allowlisted safe telemetry is summarized when the file exists.

An external harness receives runner-owned inputs, not broad manifest command
blobs: currently the appended prepared workspace path, case id, run output
directory, measured repetition number, and the explicit JSON context file. The
context JSON is versioned with `version = 1` and includes pack id/version/
description, case id/kind/loaded prompt/fixture refs/harness id and timeout,
prepared workspace path and source fixture metadata, run output directory,
repetition, task stdout/stderr paths, optional persisted `run-metadata.json`
path, optional model-call JSONL artifact path, selected adapter id/model/user
endpoint argument/effective defaults, and the pack fixture inventory with
manifest-declared relative fixture paths. It does not include raw adapter
request/response payloads, environment variables, credentials, or new result
row fields. Harness-owned model calls do not write normal adapter `raw/`
request/response artifacts unless a later result schema slice explicitly
defines how they are represented.

An external harness may inspect and mutate only the prepared workspace. It may
write the existing task stdout/stderr logs through the runner-owned capture path
under `task/<case-id>/rep-NNN.*.log` and may optionally write JSONL model-call
telemetry to the context-provided
`task/<case-id>/rep-NNN.model-calls.jsonl` path. The runner does not require,
pre-create, or add that file to `run.jsonl`. When the file exists, the runner
parses only the recommended safe telemetry shape for aggregate summaries in
`summary.md` and `benchpack report`; invalid or unsafe lines are counted but
their payloads are not reported. The recommended minimal JSONL line shape for
harness authors is one JSON object per harness-owned model call:

```json
{"schema_version":1,"sequence":1,"model":"test-model","ok":true}
```

Recommended core fields are `schema_version` as integer `1` for this
recommended shape, `sequence` as a positive integer call sequence within the
external-agent task phase, `model` as the model identifier when known, and `ok`
as a boolean success indicator. Useful optional fields include `started_at`,
`ended_at`, `duration_s`, `adapter`, `endpoint`, `response_format`,
`token_budget_field`, `finish_reason`, `prompt_tokens`, `output_tokens`,
`cached_prompt_tokens`, and a short `error` string when
`ok` is false. The summary allowlist is exactly those fields; unknown keys,
malformed JSON, wrong types, non-finite numbers, negative token counts, and
unsafe strings make a line invalid for summary purposes. Safe strings are
short strings without control characters or Unicode separator characters other
than plain spaces. `endpoint` is treated as a label, not a URL; values
containing URL schemes, query strings, or userinfo markers are invalid for
summaries. Summary output reports counts,
success/failure/error counts, unique model/adapter/endpoint labels, summed
duration, and summed token fields only. It does not report full prompts, full
responses, request bodies, headers, environment variables, API keys, bearer
tokens, credentials, or short error text. Richer harness-owned telemetry is
outside the runner-normalized contract until a later schema slice explicitly
defines it.

A deterministic local reference harness is available at
`examples/external-agent/reference-agent.py`. It demonstrates the public argv
and context handoff, validates core context fields against the appended
arguments, mutates only the prepared workspace, writes one recommended
model-call JSONL line to the context-provided path, and makes no live model
calls. It is example harness guidance only; it does not change runner parsing,
validation, result rows, summaries, reports, adapter raw artifacts, or
production agent integration.

The reference example admits context through the shared no-follow nonblocking
regular-file reader (16 MiB, strict UTF-8 and opened-file generation checks).
Duplicate JSON members at any depth and non-integer version/repetition values
(including booleans and floats) are refused before artifact writes. An atomic
context replacement can leave a complete old opened snapshot; all authority
checks use that one snapshot, never a mixture of generations.

Marker and telemetry UTF-8 bytes are both encoded, admitted and staged before
publication through held no-follow workspace/output parent descriptors. Existing
targets must be single-link regular files; they are explicitly replaceable and
retain their permissions. Missing leaves are created with mode 0600. Symlinks,
hardlinks, path traversal and changed directories/leaves are refused. A reported
publication error restores owned replacements, including the marker if log
publication fails. If rollback fails, diagnostics say so and retain original
`.benchpack-example-*.tmp` backups in the affected parent for manual recovery;
never overwrite a newer concurrent leaf during rollback. This is compensation
for filesystem errors, not a crash-atomic pair or isolation from hostile
same-user writers. Serialize attempts and recover retained originals before retrying.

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

A second deterministic example is available at
`examples/external-agent/model-call-agent.py`. It uses the same public argv and
context handoff, performs one tiny HTTP JSON request to an example-owned local
loopback endpoint supplied by `--model-call-url`, rejects credentials and query
strings in that URL, writes only the deterministic response content into the
prepared workspace, and writes one safe JSONL telemetry line to the
context-provided model-call path. The example does not call live model services
by itself and does not make the model-call log a runner schema.

A local live-evidence wrapper is available at
`examples/external-agent/codex-oss-agent.py`. It uses the same public argv and
context handoff, then runs `codex exec --oss --local-provider <provider>` in
the prepared workspace with `--sandbox workspace-write` and `--ephemeral`.
This wrapper is intended only when Codex CLI and the selected local provider
and model are already available locally, such as a local Ollama model; it is
not a cloud-backed or credential-injecting harness.

An authenticated OpenAI-compatible direct-edit wrapper is available at
`examples/external-agent/openai-direct-edit-agent.py`. It uses the same public
context handoff, calls a configured `/chat/completions` endpoint from the
operator machine, expects a JSON full-file replacement payload, and writes only
prompt-allowed workspace files. The wrapper defaults to a portable plain
non-streaming request, with explicit opt-in `--response-format json_object`
and `--response-format json_schema` modes for endpoints that support those
OpenAI-style structured-output request shapes. The JSON-schema mode constrains
the assistant payload to the direct-edit object shape and the prompt-derived
allowed path list. The wrapper validates the complete `files` array before it
writes any replacement content, rejects duplicate or disallowed paths, and
restores original file contents if an application write fails. The wrapper
defaults to `--max-tokens 4096` and sends that budget as the portable
`max_tokens` request field; operators may increase the budget and may opt into
`--token-budget-field max_completion_tokens` for endpoints or models that
require that newer OpenAI-style chat-completions field. These modes are wrapper
request options only; they do not change benchpack manifests, adapter schemas,
result rows, or default helper matrices.

Other richer harness artifacts must be explicitly named by a later
artifact/schema slice before they are allowed. It must not mutate pack-owned
fixtures, prompts, verifier scripts, source docs, `run-metadata.json`,
`hardware.json`, raw adapter artifacts, or any path outside the prepared
workspace and permitted run-output artifacts. The current contract does not
provide manifest task environment configuration, shell expansion, secret
injection, arbitrary shell commands, workspace retention, or cleanup controls.

`harness.timeout_s` remains the case-local task-phase timeout. It is separate
from adapter request timeouts, verifier `scoring.timeout_s`, and any future
whole-run timeout. This keeps runner failures, such as unsafe paths or
unwritable logs, distinct from task outcomes, such as the external harness
timing out, exiting nonzero, making no useful change, or leaving verifier
failures for deterministic scoring.

The surrounding ordering is fixed unless a later specification slice
deliberately changes it: prepare the workspace, execute the selected task
harness, capture `patch/<case-id>/rep-NNN.diff` from the run-owned prepared baseline versus
post-task workspace, run any `verify-script`, then write the result record. The
existing task logs and verifier status are sufficient for this public slice; no
new row fields are required until a real external harness proves that richer
status or reporting is necessary.

Repo-task cases use `kind = "repo"` directory fixtures as immutable source
repository snapshots:

- Files and directories under `benchpacks/<pack>/fixtures/` are pack-owned
  source artifacts. The runner must never mutate source fixture paths.
- Existing path safety still applies: fixture paths are pack-relative, must
  resolve inside the pack after following symlinks, and must not depend on
  private local paths.
- Workspace preparation also audits symlinks inside the repo fixture. Absolute
  symlinks and relative symlinks whose target resolves outside the source repo
  fixture are rejected before copying. Internal relative symlinks may be
  preserved in the disposable workspace.
- A repo-task case must reference exactly one primary `kind = "repo"`
  directory fixture. That directory is the source for the disposable workspace.
- Referenced non-repo file fixtures remain prompt/context inputs unless a later
  explicit manifest field defines another role. Directory fixtures outside
  repo-task execution remain metadata-only.
- Referenced non-repo directory fixtures are rejected for repo-task cases until
  a later contract defines their role.

Repo-task measured execution prepares a run-owned disposable copy under the
output directory before the adapter call. Workspaces use the deterministic path
`workspace/<case-id>/rep-NNN/`, including `rep-001` when the pack has one
measured repetition. The workspace lives under the run result directory, not
under the pack directory. Each measured execution gets a fresh workspace and
the runner fails rather than merging if the destination already exists.
Repo-task warmups are rejected for now. If repo-task warmups are later allowed,
each warmup must also get its own disposable workspace and must not share
mutation state with measured executions. Cleanup and retention options remain
planned; failed copies retain reported staging trees as described under
[Failed workspace preparation](#failed-workspace-preparation).

Mutation and verification are isolated to the run-owned workspace and output
directory. Pack contracts must not require implicit network access or private
host paths. Repo-task execution must not write outside the run output directory
and prepared workspace.

Current repo-task artifacts include:

- the disposable `workspace/` contents while retained locally
- `patch/<case-id>/rep-NNN.diff`, captured from workspace changes after the
  task executor phase
- `task/<case-id>/rep-NNN.stdout.log`, task stdout for the task executor phase
- `task/<case-id>/rep-NNN.stderr.log`, task stderr for the task executor phase
- `task/<case-id>/rep-NNN.context.json`, runner-owned external-agent context
  input for public `external-agent` executions only
- `task/<case-id>/rep-NNN.model-calls.jsonl`, optional external-agent
  harness-owned model-call telemetry path exposed only through the context
- `verify/<case-id>/rep-NNN.json`, structured verifier output
- `verify/<case-id>/rep-NNN.stdout.log`, verifier stdout
- `verify/<case-id>/rep-NNN.stderr.log`, verifier stderr

The current default task executor, also selected explicitly by
`harness = { id = "fenced-patch" }`, extracts the first fenced code block whose
info string is exactly `diff` or `patch` from the adapter output. That block
content is treated as a unified diff and applied inside the prepared workspace
after the adapter call and before patch capture. As a narrow fallback for
endpoint-only repo-task packs, the same fenced block may instead contain a
full-file replacement whose first content line is exactly
`*** Begin File: <repo-relative-path>` and whose final marker line is exactly
`*** End File`; trailing whitespace on the end marker is tolerated. The runner
writes only that explicit repo-relative UTF-8 file with LF-canonicalized line
endings, after applying the same workspace path boundary checks used by harness
helpers. Non-matching fenced blocks are ignored. If no matching block exists,
or if the diff/replacement block is empty, unsafe, invalid, or cannot be
applied cleanly, the runner leaves the workspace unchanged, writes a
deterministic message to task stderr, and still records the measured row. For
unified diff blocks only, a timeout during `git apply --check` also leaves the
workspace unchanged as a task outcome. If timeout occurs during the actual
`git apply` after successful preflight, the runner fails rather than recording
a possibly partial workspace as a task outcome. On success, task stdout records
a short deterministic success message and task stderr remains empty. This
remains the default behavior for current CLI repo-task runs.
The separate internal harness path is not a public executor selection system
and does not add new row fields. Runner-side callers and tests may also supply
an internal external-process harness request through `run_repo_task_executor`.
That path accepts an explicit argv sequence from runner-owned code, appends
bounded context arguments for the prepared workspace, case id, output
directory, repetition, and optional context JSON path, runs without a shell in
the prepared workspace,
captures stdout/stderr to the existing task log paths, and preserves patch
capture and verifier ordering. A clean nonzero subprocess exit and a timeout
where the runner stops the external subprocess process group and closes logs
are task outcomes represented through the existing logs and downstream verifier
result. Unsafe
argv shape, missing executable, invalid workspace/output paths, incompatible
harness combinations, or unwritable required logs remain runner failures. The
public `external-agent` CLI path now routes to this subprocess executor with an
argv loaded from `BENCHPACK_EXTERNAL_AGENT_ARGV` plus `--context <path>` to the
runner-owned JSON context file; it does not add CLI flags, manifest commands,
adapter fields, raw artifacts, or `run.jsonl` fields.

Future executor implementations, including production external harnesses and
richer agent-session harnesses,
must preserve the same surrounding order and boundaries unless a later
specification slice deliberately changes them: workspace preparation first,
task execution inside the prepared workspace second, patch capture third,
verifier execution fourth, and reporter record last. Task environment
configuration, repo-task warmups, workspace retention options, richer task
status/reporting, pack-level harness defaults, and production external
coding-agent integration remain planned follow-ups rather than current support.

Raw model request/response artifacts under `raw/` stay conceptually separate
from repo-task workspace and verifier artifacts. Measured repo-task
`run.jsonl` rows record prepared workspace metadata:
`workspace.path`, `workspace.source_fixture_id`, and `workspace.source_path`.
`workspace.path` is relative to the run output directory, and
`workspace.source_path` is the manifest-declared fixture path rather than an
absolute resolved path. They also record `patch.path`, a run-relative path to
the deterministic diff artifact under `patch/<case-id>/rep-NNN.diff`, including
`rep-001` for single-repetition packs. Empty workspace changes still produce an
empty patch file and a `patch.path` entry. They also record `task.stdout_path`
and `task.stderr_path`, run-relative paths to
`task/<case-id>/rep-NNN.stdout.log` and
`task/<case-id>/rep-NNN.stderr.log`, including `rep-001` for
single-repetition packs. For measured repo-task rows using
`scoring.mode = "verify-script"`, records also include `verify.path`,
`verify.stdout_path`, `verify.stderr_path`, `repo_task.status`, and
`repo_task.verify_exit_code`. `repo_task.status` is `"passed"` when the
verifier exit code is `0` and `"failed"` when it is nonzero or when the
verifier times out. `repo_task.verify_exit_code` records the integer process
exit code, or `null` when no exit code exists because the verifier timed out.
Top-level `scoring` is `{"mode": "verify-script", "passed": <bool>}` from that
verifier outcome. Curated result commits may include small summaries,
`hardware.json`, and compact `run.jsonl` rows, plus small intentional artifacts
such as patch diffs or `verify.json` when they are needed to explain a result.
Full disposable workspaces and large execution logs should normally stay local
or ignored.


Manifest loading requires string `expected` for `contains` and string
`pattern` for `regex`, and compiles regex patterns before execution. Empty
strings are valid. JSON-schema decoding rejects non-JSON numeric constants in
both schemas and model outputs. Decimal and exponent literals must fit the
decimal representation and pass the finite float overflow check. Numeric
equality, bounds, and integer checks use the exact values from both documents.
Integer literals are not limited to float range, but remain subject to
Python's integer string digit limit (4300 digits by default). The `integer` type
accepts finite mathematically integral numbers such as `1.0` and `1e0`,
excluding booleans and fractions.

Existing `contains`, `regex`, and `json-schema` scoring modes score prompt
output. `json-schema` parses raw adapter output text as JSON and validates it
against a pack-local schema subset; malformed JSON or shape mismatches are
ordinary scoring failures. `verify-script` is implemented only for measured
`repo-task` executions: exit code `0` means pass, nonzero means fail, timeout
means fail with a null verifier exit code, and the verifier receives the
prepared workspace plus declared case/run metadata as command-line inputs. The
runner always writes the deterministic verifier JSON/stdout/stderr artifact
paths for a measured verifier attempt. On timeout, stdout/stderr logs are still
created, bytes within the log ceilings are preserved, and the
structured verifier JSON is created or corrected with `exit_code: null`,
`passed: false`, `timed_out: true`, and the actual configured `timeout_s`
value. If `scoring.timeout_s` is absent from the effective `verify-script`
scoring table, the verifier timeout remains `300.0` seconds. If
`scoring.environment` is absent
from the effective `verify-script` scoring table, verifier subprocesses inherit
the current runner environment. If it is present, its string keys and string
values are overlaid onto a copy of that environment for the verifier only.
Timeout and environment configuration are not repeated as normal top-level
`run.jsonl` fields, and environment values are not written to `run.jsonl` unless
the verifier script itself emits them in its own JSON or logs. Non-repo-task
cases that request `verify-script` fail clearly instead of falling back to
prompt-output scoring.


### Verifier timeout cleanup

Verifier stdout/stderr are drained through bounded pipe chunks into owned log
files. Each stream is limited to 8 MiB and the pair to 12 MiB; only bytes within
both allowances are written. Overflow stops the process group and records
`output_limit: true`, `passed: false`, and `exit_code: null`, even if the leader
exits zero. Queue and reader buffers retain only a fixed number of 64 KiB chunks.
Internal diagnostics retain at most the final 64 KiB per stream, decoded as UTF-8 with replacement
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


## Runtime Adapters

Adapters should hide request differences while preserving backend-specific metrics
where they are useful.

Required first:

- `openai-chat`: OpenAI-compatible `/v1/chat/completions`.
- `ollama-generate`: Ollama `/api/generate`, using native duration fields.

Both core adapters reject duplicate decoded JSON member names at every object
depth before extracting text or metrics, including extensions, nested usage and
OpenAI SSE events. Escaped spellings of the same name also conflict. Such
responses fail with fixed parse diagnostics (HTTP errors retain their status),
empty scoring output and unset token/rate/TTFT metrics; wall time remains measured.
The raw artifact retains up to 2000 characters of the conflicting response/event
as text, without publishing a last-member-wins interpretation. Earlier valid SSE
text remains diagnostic only. Subsequent cases can still run.

Likely next:

- `mlx-lm-cli`: direct `mlx_lm.generate` or a small Python wrapper, only if
  `mlx_lm.server` validation shows the OpenAI-compatible adapter is
  insufficient; see D-010 in `docs/decisions.md`.
- `llama-completion`: llama.cpp `/completion` for prompt-completion metrics.
- `agent-proxy`: record/replay for real coding-agent sessions.

## Metrics

Every run should record:

- wall-clock start/end/duration
- runtime adapter and endpoint
- model name and quantization label if known
- prompt bytes and estimated or reported prompt tokens
- cached prompt tokens when the backend reports prompt-cache hits
- generated bytes and estimated or reported output tokens
- time to first token when streaming is available
- prompt/prefill tokens per second when reported or measurable
- decode tokens per second
- total tokens per second
- process memory and GPU memory when available
- exit status and error payloads
- scoring result for deterministic packs

For `openai-chat`, `timing.ttft_s`, `timing.prefill_tps`, and
`timing.decode_tps` are populated when the pack sets `defaults.stream = true`
and the endpoint returns streaming chunks. TTFT is measured from request send to
the first non-empty `delta.content` chunk. `prefill_tps` is approximated as
reported prompt tokens divided by TTFT; `decode_tps` is approximated as reported
output tokens divided by post-TTFT wall time. These rates include transport and
server scheduling overhead because OpenAI-compatible streaming APIs do not
expose native prefill/decode durations.

The `openai-chat` streaming path requests `stream_options.include_usage` so
token counts can be captured when the server supports OpenAI's streaming usage
chunk. Some OpenAI-compatible local servers may reject that option; those runs
are recorded as adapter errors rather than silently retrying with different
request semantics unless the user explicitly selects the compatibility mode
described below. With `--openai-stream-usage omit`, streamed output and
`timing.ttft_s` are still measured from content chunks, but `tokens.prompt`,
`tokens.output`, `tokens.cached_prompt`, `timing.prefill_tps`, and
`timing.decode_tps` remain null when the endpoint does not report usage.

Nonstream `openai-chat` success requires a JSON object with no `error` key and a
nonempty `choices` array of object messages with explicit string or null content.
The first choice supplies scoring text; empty strings and null content are valid
empty completions. Optional usage may be absent/null, or an object with optional
integer/null `prompt_tokens`, `completion_tokens`, and `total_tokens`
between 0 and `2**53 - 1` (the interoperable JSON integer range)
(no boolean counts). Malformed or undecodable responses and backend errors in
HTTP-success envelopes fail one case with empty output and unset token metrics;
later cases continue. Raw decoded JSON or undecodable response text remains
available in the response artifact for diagnosis.

When OpenAI-compatible usage includes
`usage.prompt_tokens_details.cached_tokens`, `openai-chat` normalizes that count
as `tokens.cached_prompt` for both streaming and non-streaming responses.
Adapters and backends that do not report an equivalent value write
`tokens.cached_prompt = null`. The field records reported prompt-cache hits; it
does not by itself prove that two compared runs used equivalent cache state.

`openai-chat` can optionally authenticate to OpenAI-compatible endpoints with a
bearer token read from an explicitly named environment variable. The CLI option
is `--openai-api-key-env <ENV_NAME>`. When supplied, the adapter reads
`ENV_NAME` at request time and sends `Authorization: Bearer <value>` on both
streaming and non-streaming HTTP requests. When omitted, no Authorization
header is sent, and the runner does not implicitly read `OPENAI_API_KEY` or any
other default secret variable. If the option is supplied but the named
environment variable is missing or empty, the adapter fails deterministically
with an error that names only the environment variable. Endpoint URLs must be
well-formed HTTP(S) URLs without userinfo. Authenticated remote endpoints require
HTTPS; HTTP is allowed only for explicit `localhost` or loopback IP literals
(no DNS-based loopback inference). Unauthenticated local-runtime HTTP remains
supported. CLI preflight validates this before output creation/replacement, and
the adapter rechecks before writing raw artifacts or calling transport.

Raw request artifacts contain the JSON body only, without headers. Compact
adapter errors use fixed categories (`transport error`, response/stream parse
error, incomplete stream) or HTTP status codes, never backend response or
exception text. OpenAI and Ollama result endpoints contain the resolved
origin/path without userinfo, URL query strings or fragments; the actual request
retains its configured transport credentials/query and existing URL resolution.
`run.jsonl` and generated
summaries, including registry metadata imported from these new runs, therefore
do not inherit endpoint credentials or transport exception text. Historical
artifacts are not rewritten; inspect/redact them before import or sharing.
Raw response artifacts intentionally retain backend bodies, invalid events and
transport diagnostics for local debugging, which can include echoed secrets.
Treat `raw/` as private and inspect/redact before sharing; it is not covered by
the compact-error privacy guarantee. Do not place credentials in endpoint paths,
prompts, model names, run metadata, or other user-controlled result fields.
External-agent context contains the configured environment variable name, never
the resolved header value. Context files retain the full configured endpoint
(including query/fragment) for harness transport fidelity and must be treated as
private, just like raw responses. Harnesses own their own transport policy.

Both core adapters attempt HTTP client cleanup exactly once per acquired client.
An ordinary close exception preserves an existing transport, HTTP, parse or
incomplete-stream failure and cannot replace a pending exception. If cleanup
alone fails after a completed response, return a controlled failed result with
`error="client cleanup error"`, empty scoring output and unset token, backend,
rate and TTFT metrics. Keep wall time and private raw response evidence. Later
cases continue without automatic retries. Cancellation and system-exit
exceptions are not converted into case results.


## CLI

The runner exposes subcommands for executing packs, comparing existing result
directories, rendering read-only Markdown reports from existing results, and
building a local SQLite index over existing result artifacts.

### `benchpack run`

```text
benchpack run <pack> --adapter <adapter> --model <model>
                     [--endpoint <url>]
                     [--out <dir>]
                     [--host-label <label>]
                     [--run-metadata <json-file>]
                     [--openai-stream-usage {include,omit}]
                     [--openai-api-key-env <ENV_NAME>]
                     [--force]
```

- `<pack>` is either a path to a pack directory containing `benchpack.toml`
  or a pack name resolved under `benchpacks/<name>/`.
- `--adapter` selects a registered adapter (`openai-chat`, `ollama-generate`).
- `--model` is passed verbatim to the adapter.
- `--endpoint` is the runtime URL. Adapters resolve a base URL against their
  conventional path (e.g. `/v1/chat/completions`, `/api/generate`); the
  resolved URL is recorded in each result record as `endpoint` (OpenAI queries
  and fragments are omitted from compact records).
- `--openai-stream-usage` controls only `openai-chat` streaming request bodies.
  The default `include` sends `stream_options: {"include_usage": true}` when
  the pack requests streaming. `omit` still sends `"stream": true` but leaves
  out the `stream_options` key for endpoints that reject OpenAI streaming usage
  options. The option does not change non-streaming `openai-chat` requests.
- `--openai-api-key-env` controls only `openai-chat` HTTP authentication. When
  supplied, the adapter reads the bearer token from the named environment
  variable and sends `Authorization: Bearer <token>` on each request. The
  option is explicit and opt-in; the runner does not automatically read
  `OPENAI_API_KEY`. The environment variable name may appear in adapter
  defaults and external-agent context. Raw request bodies exclude headers;
  raw responses may contain backend-echoed credentials and are private. Compact
  rows/errors/summaries exclude resolved headers and backend error text. Do not
  put credentials in task logs, run metadata, reports or committed documentation.
- `--out` overrides the output directory. The default is
  `results/<YYYY-MM-DD>-<host-label>/`.
- `--host-label` overrides the auto-derived host label used in the default
  `--out` path.
- `--run-metadata` points at a user-supplied JSON object. When supplied, the
  runner validates it before creating or replacing the output directory and
  writes the normalized object to `run-metadata.json` beside the result.
  Validation and JSON serialization finish before staging a unique sibling
  temporary file; atomic replacement publishes the complete artifact. A write
  or replacement failure preserves existing provenance bytes and removes only
  the temporary file owned by that call. Existing file permissions are retained;
  new files honor the process umask. This guarantees atomic visibility, not
  durability across crashes or power loss.
  Intended fields are structured runtime, model, and operating-condition notes,
  not autodiscovered facts.

### `scripts/benchpack-tmux-matrix`

The repository also ships a narrow operational helper that renders or launches
sequential tmux windows around existing `benchpack run` commands. Its default
matrix remains `smoke-chat`, `runtime-sweep`, `desktop-django-wrap`, and
`patch-from-failure`; named pack sets and positional packs are explicit
operator choices. The helper requires `--adapter`, `--host-label-prefix`, and
`--run-metadata`, passes through optional endpoint, streaming usage,
authenticated endpoint environment-variable name, and `--force`, and does not
change pack semantics, result schemas, metadata schemas, server lifecycle, SSH,
artifact pullback, or reporting behavior.

The helper supports an opt-in `--preset qwen36-27b-strict-gguf` for the
validated Qwen3.6 27B strict-GGUF lane. When omitted, that preset supplies
`--model qwen36-27b-q4km` and
`--endpoint http://127.0.0.1:18082/v1`; explicit `--model` or `--endpoint`
arguments override those defaults. The preset is scoped to the exact
`Qwen3.6-27B-Q4_K_M.gguf` `llama-server --reasoning off` workflow and does not
add `endpoint-python-correctness` to the default four-pack matrix.

The recommended `--run-metadata` shape is permissive and optional by field:

```json
{
  "host": {
    "identity": "apple-m4-max-studio-128gb",
    "display": "Apple M4 Max Mac Studio (128 GB)"
  },
  "runtime": {
    "name": "llama-server",
    "version": "9010",
    "command": "llama-server --model ...",
    "options": {
      "ctx_size": 4096,
      "gpu_layers": "auto"
    }
  },
  "model": {
    "id": "qwen2.5-0.5b-instruct-q4_k_m",
    "canonical_id": "qwen2.5-0.5b-instruct",
    "display_name": "Qwen2.5 0.5B Instruct",
    "source": "local-gguf",
    "quantization": "Q4_K_M",
    "sha256": "..."
  },
  "operating_conditions": {
    "power": "not captured",
    "thermal": "not captured",
    "background_load": "no intentional throttling setup"
  },
  "notes": "optional short note"
}
```

Validation is deliberately small: the metadata file must exist, parse as JSON,
and have a JSON object at the root. If present, `host`, `runtime`, `model`, and
`operating_conditions` must be JSON objects, and `notes` must be a string.
Optional `host.identity`, `host.display`, `model.canonical_id`, and
`model.display_name` values must be non-empty strings. These fields provide
stable browse facets without replacing raw hostnames, model ids, artifacts, or
quantization fields. Missing fields are allowed. The runner does not infer runtime version, server
command, model checksum, quantization, context size, cache settings, power
state, thermal state, or background load.

### Pack-driven repetitions and warmup

`benchpack run` executes the ordered cases from the pack manifest. Each case may
run more than once based on `[defaults]` in `benchpack.toml`:

- `defaults.warmup` is the number of unrecorded warmup executions per case.
  It defaults to `0` and must be a non-negative integer.
- `defaults.repetitions` is the number of measured executions per case. It
  defaults to `1` and must be a positive integer.

For each case, warmup executions run first with the same adapter, model,
endpoint, prompt, and request defaults as measured executions. Warmups write raw
request/response files for debugging, but they are not scored and do not appear
in `run.jsonl` or `summary.md`.

Measured repetitions run after warmup and each measured execution appends one
record to `run.jsonl`. When `repetitions > 1`, each measured record includes a
top-level reporter-owned `repetition` field with a 1-based integer. Single
repetition packs keep the previous record shape and do not include
`repetition`.

### Output directory collision

The runner refuses to write into an output directory that already contains a
`run.jsonl`. This prevents two runs sharing the same `<date>-<host-label>`
from interleaving result rows or overwriting each other's `raw/` files.

- Pass `--force` to delete the existing dedicated run directory before the new run starts.
  Resolved output must not overlap the pack directory, declared fixtures, or
  supplied run-metadata file, including paths reached through symlinks and
  other filesystem aliases (for example case-insensitive names). This
  guard runs before adapter construction or output mutation, with or without
  `--force`; choose a separate `--out` directory when refused.
- Or pass `--out <dir>` to write somewhere distinct.

`run.jsonl` itself is append-only within a single run: the reporter appends
one record per measured execution as it executes. Nonfinite values in optional
timing, token, and resource fields are written as `null`. Other nonfinite
values, including required wall time and arbitrary scoring metrics, cause a
record encoding error before any bytes are appended.

### `benchpack compare`

```text
benchpack compare <result-dir> <result-dir> [<result-dir> ...]
```

`benchpack compare` reads existing result directories and writes only a textual
comparison to stdout. Each argument must be a directory containing `run.jsonl`;
passing a `run.jsonl` file directly is not supported in the first compare
slice.

The command exits nonzero with a clear message when fewer than two inputs are
provided, an input is not a result directory, `run.jsonl` is missing or cannot
be opened or read, the file contains no JSON records, or a JSONL row cannot be
parsed as a JSON object. Reports over result directories use the same controlled
diagnostic for open and read errors.

Comparison summaries admit at most 100,000 rows, calculated as the number of
runs times the number of distinct (pack id, case id) pairs across those runs.
Missing-case placeholders count toward the limit. Compare and report, including
registry-backed reports, reject larger summaries before constructing any rows.
Split large input selections into smaller groups.

The initial summary is intentionally small and deterministic:

- Inputs are identified by directory basename and path.
- Records are grouped by case identity — pack id plus case id — and input run,
  in one pass per input. Equal case ids from different packs are distinct cases;
  when the inputs mix pack ids, case cells render as `<pack id>/<case id>`.
- Case order follows first appearance across the compared rows.
- Run labels, case ids and other record-derived text are untrusted. Table cells
  collapse control and line-separator characters to spaces, render `&`, `<` and
  `>` as HTML entities and backslash-escape `\`, `|`, backticks and square
  brackets; input bullets and per-case warnings use code spans with a long
  enough fence, and pack-version warnings use the table-cell escaping. The same
  rules apply to `benchpack report` and to the tables in run `summary.md` files.
  Run summaries also render hardware and runtime metadata fields as literal
  text. Notes retain paragraph breaks and fold line breaks within a paragraph
  to spaces. The normalized `run-metadata.json` retains the original text values.
- `rows` counts measured records, `ok` counts rows with `ok = true`, and
  `failed` counts all other rows. Only successful rows supply metric samples.
- `wall_s`, `ttft_s`, `decode_tps`, `total_tps`, and `tokens.output` are
  summarized with overflow-safe finite medians.
- `timing.prefill_tps` is summarized with overflow-safe finite medians but displayed as
  `prefill_tps med` only when the case-level `prefill parity` status is
  `comparable`; all other statuses render `—` for that column.
- `tokens.prompt` is summarized with overflow-safe finite medians when numeric samples
  are present so cache interpretation is visible beside generated-token counts.
- `tokens.cached_prompt` is summarized with overflow-safe finite medians over
  valid samples, and `cache rows` displays valid cached-token rows over
  successful rows for the case/run group. A cached count greater than the
  same row's valid prompt count is ignored and leaves cache coverage incomplete.
  A missing prompt count still prevents prompt parity.
- `prefill parity` displays a deterministic case-level pack version and prompt/cache
  comparability status repeated on each run row for that case.
- Null, boolean, non-numeric, non-finite, negative timings/rates,
  fractional/negative token counts and token integers that cannot convert
  exactly to finite floats are ignored; a metric with no valid numeric samples is displayed
  as `—`. Other rows still contribute, and input artifacts remain unchanged.
- Differing `pack.id` or `pack.version` values produce a warning because
  cross-pack comparisons are not reliable.
- Incomplete cache metadata produces a per-case warning when any compared
  case/run group has successful rows without valid `tokens.cached_prompt`.
- When all compared runs for a case have successful rows and every successful row in those
  case/run groups has a numeric `tokens.prompt` value, but the resulting
  `tokens.prompt` medians differ, compare warns that cache parity is not
  comparable across different prompts.
- When all compared runs for a case have complete cache metadata but cached
  prompt-token medians differ, compare warns that prefill speed should not be
  compared.
- When a compared input has no rows for a case that appears in another input,
  compare displays `0/0` cache coverage for that missing case/run group and
  suppresses prompt-token and cached-token median mismatch warnings for that
  case.

The `prefill parity` status uses the following priority order:

1. `missing-case`: at least one compared run has zero rows for the case.
2. `no-success`: at least one present case/run group has no successful rows.
3. `pack-version-diff`: the case's pack version differs across runs. An absent
   or null version agrees only with another absent or null version.
4. `prompt-missing`: successful rows lack valid `tokens.prompt` evidence.
5. `prompt-mixed`: prompt counts vary within successful rows of a run/case.
6. `prompt-diff`: complete homogeneous prompt counts differ across runs.
7. `cache-missing`: prompt parity holds, but successful cache evidence is incomplete.
8. `cache-mixed`: cached prompt counts vary within successful rows of a run/case.
9. `cache-diff`: complete homogeneous cache counts differ across runs.
10. `comparable`: all runs have successful rows, agreeing pack versions, and
    complete homogeneous prompt/cache counts which match across runs.

`prefill_tps med` is a gated speed column, not independent parity evidence. It
uses only normalized `run.jsonl` `timing.prefill_tps` values that pass the
shared numeric metric filter, and it remains `—` for all other statuses,
even if timing values exist. New
normalized rows can include
`tokens.prompt` and `tokens.cached_prompt`, but older rows may lack one or both
fields and missing values are not parity evidence. The table shows cache
metadata coverage because missing cached-token metadata is a common parity
blocker; prompt-token coverage is used internally for prompt mismatch warnings
but is not rendered as a separate column. Compare uses only normalized
`run.jsonl` fields for prompt/cache reporting and does not infer prompt or
cache state from prompt length, raw artifacts, timing fields, or backend-specific
durations.
The 2026-04-29 `llama-server` runtime-sweep rows were warm-cache rows. Compare
output must not be interpreted as cross-server cold prefill speed unless cache
parity is established separately.

### `benchpack report`

```text
benchpack report <result-dir> [<result-dir> ...]
benchpack report --set <manifest.toml>
```

The report renderer displays `—` in the pack column when a run has no pack
version entries. It shows one label for a single pack version and lists the
labels for mixed runs.

`benchpack report` reads existing result directories and writes only Markdown to
stdout. Each input must be a directory containing `run.jsonl`; when
`hardware.json` is present beside it, the report includes host identity fields
such as `hostname`, `chip`, `hardware_model`, `hardware_model_name`,
`hardware_model_identifier`, `ram_mb`, `os`, and `gpus`. Missing
`hardware.json` is tolerated and reported explicitly. Read failures, invalid
UTF-8, and JSON parsing failures in a hardware sidecar produce a report error.
Hardware JSON objects require unique decoded member names at every depth.
The fallback hardware read uses the opened regular file and the 64 MiB result
sidecar limit. Oversized or changing hardware files fail the report.
The fallback decoder also rejects nonfinite numbers at every depth, including
NaN, Infinity, and exponents that overflow the floating-point range.
When `run-metadata.json` is present, the report includes a concise table for the
user-supplied runtime, model, operating-condition, and notes fields. Missing
`run-metadata.json` is tolerated and reported explicitly, including when it
disappears before the read can open it. Other read errors and malformed
metadata fail with a clear error. An explicit `benchpack run --run-metadata`
path must be readable. The report opens both sidecars relative to a directory
descriptor whose device and inode match the one that supplied `run.jsonl`.
An exchanged directory or retargeted input alias fails the report. Sidecar
opens refuse symlinks and hold the checked directory through each read.
When external-agent model-call JSONL artifacts exist
under `task/<case-id>/rep-NNN.model-calls.jsonl`, the report includes aggregate
safe telemetry summaries. Missing model-call logs are tolerated. Malformed or
unsafe JSONL lines are counted as invalid without echoing their payloads. When
repo-task rows include `repo_task`, the report includes compact
`Repo-Task Outcome Summary` and `Repo-Task Outcomes` tables derived from
existing row fields and patch artifacts. The summary section counts rows by
report-only outcome label across the full report set and per individual run.
The detail table shows case, repetition,
`repo_task.status`, verifier exit code, scoring result, patch byte count when
the patch artifact is available under the result directory, and a report-only
outcome label such as `passed`, `failed-no-mutation`,
`failed-source-mutation`, `failed-non-source-mutation`, or
`failed-unknown-mutation`. The source/non-source split is derived from patch
artifact paths only; generated/cache artifacts such as `__pycache__` and
`.pytest_cache` do not count as source mutations. A Git rename counts as a
source mutation when either its former or current path is a source path.
The patch byte count and paths are both derived from one bounded snapshot through a single
opened descriptor: the patch path is walked component by component from the
result directory without following symlinks, must name a regular file (FIFOs
and devices are refused without blocking), and is read up to 8 MiB
(`MAX_PATCH_OUTPUT_BYTES`). Unsafe or unavailable patches report no byte count;
oversized or non-UTF-8 patches report their size but unknown paths. Either way a
failed row is `failed-unknown-mutation`. This is a read-only summary and does
not add fields to `run.jsonl`.

The optional `--set <manifest.toml>` mode loads a source TOML report-set
manifest and expands it to the same existing result-directory inputs before the
normal report loader runs. `--set` and positional result directories are
mutually exclusive, and the command requires exactly one input source: either
one or more positional result directories or one report-set manifest. The
manifest must be a regular file of at most 1 MiB (`MAX_REPORT_SET_BYTES`) and
valid UTF-8; oversized, non-regular, non-UTF-8, unparseable or excessively
nested manifests fail with a report error before any result directory is
inspected. The reader checks the opened file's size and nanosecond timestamps
for detected in-place changes before parsing. An atomic pathname replacement
leaves the originally opened generation readable. The manifest shape is
intentionally narrow:

```toml
version = 1
result_dirs = [
  "results/<date>-m5-max-runtime",
  "results/<date>-m4-max-runtime",
]
```

`version` is optional; when present it must be integer `1`. `result_dirs` is
required and must be a non-empty list of non-empty strings. Relative
`result_dirs` entries resolve relative to the manifest file's parent directory;
absolute paths are accepted only as normal result-directory inputs and remain
the user's responsibility. Malformed TOML or invalid schema fails with a clear
report error and no traceback. Missing `run.jsonl` in an expanded directory
continues to fail through the existing result loader.

The report is meant to be pasted into run notes or used as a comparison-report
skeleton. It summarizes:

- input result directories and row counts
- pack id/version values
- adapter, model, and endpoint values from normalized rows
- user-supplied runtime/model/operating metadata when `run-metadata.json`
  exists
- external-agent model-call summary counts, success/failure/error counts,
  unique model/adapter/endpoint/request-shape/finish labels, summed duration,
  and summed token fields when optional model-call logs exist
- repo-task outcome summaries when `repo_task` rows exist, including patch byte
  counts and no-mutation versus mutation-visible failure labels
- row and `ok` counts by run/case
- scoring pass, fail, and unscored counts by run/case
- the same median wall time, TTFT, prefill TPS, decode TPS, total TPS, output
  tokens, prompt tokens, cached prompt tokens, cache rows, warnings, and
  `prefill parity` statuses used by `benchpack compare`

The report command is read-only: it does not execute packs, collect hardware,
load adapters, read `raw/`, write result artifacts, mutate result directories,
copy result files, schedule tmux sessions, perform SSH, manage remote hosts, or
change `benchpack compare` behavior. Report-set manifests are only an input
expansion step. The command may parse optional `run-metadata.json` for display,
but compare remains independent of that artifact. Its comparison section reuses
the compare summarization and parity helpers so report medians and statuses do
not silently diverge from `benchpack compare`.

### `benchpack registry import`

```text
benchpack registry import --db <sqlite-db> <result-dir> [<result-dir> ...]
```

`benchpack registry import` creates or updates a local SQLite index over
existing result directories. It is an indexing workflow, not a new benchmark
artifact authority: `results/<date>-<host-label>/`, `run.jsonl`,
`hardware.json`, `run-metadata.json`, pack manifests, and intentionally retained
artifacts remain the canonical evidence.

Each input must be a result directory containing a non-empty `run.jsonl`. The
importer validates that every row is a JSON object with the normalized runner
fields needed for indexing: pack id/version, case id, adapter, endpoint, model,
boolean `ok`, `timing` object, `tokens` object, optional positive integer
`repetition`, optional scoring object with boolean `passed`, and optional
`repo_task` verifier status. Optional `hardware.json` must be a JSON object
when present. Optional `run-metadata.json` uses the same permissive validation
as `benchpack run --run-metadata` and `benchpack report`.

The SQLite schema version is `4`, recorded in `PRAGMA user_version` and a
`registry_meta` row. The schema stores:

- one `runs` row per canonical result-directory path, with import time,
  `run.jsonl` SHA-256, row count, compact JSON lists of pack ids/versions,
  adapters, models, and endpoints, optional hardware and run-metadata JSON, and
  selected host/runtime/model metadata columns for filtering;
- one `result_rows` row per `run.jsonl` record, with normalized pack/case,
  repetition, adapter/model/endpoint, `ok`, timing metrics, token metrics,
  scoring mode/pass state, repo-task verifier status, and a compact
  sort-keyed JSON re-encoding of the normalized row.
- one `result_case_stats` row per imported run/pack-version/case, with row
  counts, ok counts, prompt-token coverage and median, cached-prompt-token
  coverage and median, and prefill-TPS coverage and median.
- one `agent_wrap_runs` row per curated hard one-shot Django/Electron wrapping
  result, with stable label, target, model, harness, provider, thinking/effort,
  wall-clock timing, diff size, verification, artifact, and notes columns.

Schema version `4` adds canonical host/model identity and display columns to
`runs`, canonical model identity/display columns to `result_rows`, and
canonical model identity/display plus quantization columns to
`agent_wrap_runs`. Import prefers explicit `host.identity`, `host.display`,
`model.canonical_id`, and `model.display_name` metadata. Historical rows fall
back to captured chip/model/memory host data and maintained base-model alias
normalization. Original hostnames, platforms, model ids, and artifacts remain
stored; this normalization is for stable browse facets and does not infer
comparability. Inferred Apple host facets group by chip and memory so older
rows that omitted the Mac form factor do not split from newer rows for the same
machine class; the captured hardware model remains provenance. Discrete-GPU
hosts prefer GPU model and VRAM over a generic Linux image hostname.
Mixed-model result directories retain a per-result-row canonical
identity instead of applying one run-level identity to every row. Import
refuses databases whose `PRAGMA user_version` or registry metadata version is
newer than the client supports, without changing their schema markers.
Comparison-matrix aggregation groups by raw model as well as run, pack, and
case, so two models measured on the same case remain distinct rows.

Schema version `2` also promotes registry-facing comparability anchors from
optional `run-metadata.json` into nullable `runs` columns: `comparison_mode`,
`comparison_boundary`, host label and repo commit, runtime endpoint and
options, model artifact repo/file/revision/checksum, quantization, and
operating-condition notes for power, thermal state, and background load. These
fields are indexing aids for future comparison views. They do not change
`run.jsonl`, infer parity that was not recorded, or replace compare's
case-level prompt/cache parity checks. Empty strings in these optional string
anchors are indexed as absent (`NULL`), matching the registry's nullable-field
semantics for missing metadata.

Schema version `3` adds the `agent_wrap_runs` table for curated one-shot
agent-wrap rows that do not arrive through ordinary `run.jsonl` benchpack
execution. Import is idempotent by row label, prunes rows from the same
dataset source when their labels disappear from the current source file, and
stores compact raw row JSON for auditability.

The `runs.host_hostname` and `runs.host_platform` filter columns come from
`hardware.json`. The run-label and repo-commit host filters come from
`run-metadata.json` (`host.label`, `host.repo_commit`, or the legacy
`repo.commit` fallback) because they describe the benchmark campaign rather
than the machine probe.

Re-importing the same result directory updates the `runs` row and replaces its
indexed `result_rows` and `result_case_stats`. This keeps the database aligned
with the current artifact contents without appending duplicate rows.

The command writes only the requested SQLite database. It does not mutate result
directories, write report artifacts, copy raw payloads, inspect `raw/`,
workspace, task, patch, verify, or model-call artifacts, execute packs, contact
endpoints, collect hardware, run compare/report, perform SSH, or create a public
submission bundle. The local registry may store the canonical local result
directory path for idempotent re-imports; public bundle/export privacy rules
are handled by the separate bundle command below.

Registry commands close owned database connections deterministically after
commit or rollback, including interruption. Report, query and site selections
may exceed SQLite's per-statement parameter limit: the reader batches parameters
within one read snapshot, deduplicates selected ids/labels and preserves global
ordering. A query's `--limit` applies once to the final selection. Missing
selectors fail the whole operation before any site files are published.

### `benchpack registry duplicates`

```text
benchpack registry duplicates --db <sqlite-db>
```

`benchpack registry duplicates` is a read-only inspection command over an
existing schema version `4` registry. It groups imported `runs` rows by the
registry-stored `run_jsonl_sha256` value and prints only groups where more than one
run has identical `run.jsonl` contents. Each duplicate entry includes the
registry run id, label, row count, import time, and indexed result-directory
identity. A single query retrieves the duplicate members. Groups appear in
order of their earliest registry run ID, with members ordered by run ID.
If no duplicates are present, the command prints a compact
no-duplicates message and exits successfully.

This is duplicate visibility, not automatic moderation or deletion. It does not
mutate the database, mutate result directories, compare raw artifacts, inspect
omitted bundle artifacts, infer semantic equivalence for different `run.jsonl`
contents, or contact endpoints. Re-importing the same result directory still
updates that directory's single registry row rather than creating a duplicate.

### `benchpack registry query`

```text
benchpack registry query --db <sqlite-db> [--run-id <id> ...]
benchpack registry query --db <sqlite-db> [--label <label> ...]
benchpack registry query --db <sqlite-db> [--pack <id>] [--case <id>] [--adapter <id>] [--model <id>]
benchpack registry query --db <sqlite-db> [--host-label <label>] [--runtime <name>] [--quantization <value>]
benchpack registry query --db <sqlite-db> [--ok true|false] [--scoring-passed true|false] [--limit <n>]
```

`benchpack registry query` is a read-only JSON query over an existing schema
version `4` registry. With no selectors, it searches every imported run ordered
by registry id and row index. `--run-id` and `--label` mirror the registry
report selectors and are mutually exclusive. Additional filters match indexed
normalized fields exactly: pack id, case id, adapter id, model id, host label,
runtime name, model quantization, adapter `ok` state, and deterministic
`scoring.passed` state. `--limit` bounds the number of result rows returned.

The command emits a JSON array. Each item contains compact run identity fields,
the normalized result-row fields used by reports (`pack`, `case`, repetition,
adapter/model/endpoint, timing, tokens, scoring, and repo-task verifier state),
and selected host/comparison/runtime/model metadata that was indexed from
`hardware.json` and `run-metadata.json`.

This is a local machine-readable query API over compact SQLite rows, not an
artifact reader or hosted service. It does not require source result
directories to exist, mutate the database, read `raw/`, workspaces, task logs,
verifier artifacts, patch files, or model-call logs, contact endpoints, infer
missing metadata, or create hosted upload/review state.

### `benchpack registry agent-wrap`

```text
benchpack registry agent-wrap import --db <sqlite-db> <agent-wrap-json>
benchpack registry agent-wrap query --db <sqlite-db> [--status <status>] [--harness <id>]
benchpack registry agent-wrap query --db <sqlite-db> [--provider <id>] [--model <id>] [--thinking <level>]
benchpack registry agent-wrap query --db <sqlite-db> [--limit <n>]
```

`benchpack registry agent-wrap import` validates a normalized curated one-shot
agent-wrap dataset and writes it into the SQLite `agent_wrap_runs` table. The
source dataset schema version is `1`; each row must carry explicit target,
status, model, harness, provider, thinking/effort, timing, diff, verification,
artifact, and notes fields. Labels are unique within the dataset and are the
database idempotency key. Re-import converges rows for the same dataset source
to the current file by deleting source-matched labels that are no longer
present.

Agent datasets are admitted before database creation or mutation: at most
16 MiB of actual UTF-8 input and 10,000 rows. The leaf path must be a regular
file, without a symlink; its parent directory may be reached through a link.
Size and contents come from one descriptor, with an actual read limit even
if the file grows. Before decoding, import verifies that the opened generation
stayed stable and the bytes read match its initial size. Atomic pathname
replacement preserves admission of a complete, unchanged opened generation.
Duplicate JSON members at every object depth are refused
without including member names or values in the error. Repeated array values
are allowed. Split larger curated histories into independently owned sources.
Wall time must be finite, nonnegative and representable as a float; diff and
node-test counters must be nonnegative signed 64-bit integers. Validation
finishes before opening a write transaction. Pruning and every upsert form
one transaction: a late SQL failure or interruption restores the previous
source rows, earlier updates, unrelated sources and schema together. Retrying
the same dataset converges to one row per label. Pruning reads the source's
stored labels and deletes stale ones in batches, so a dataset within the row
limit also fits connections with a small SQLite variable limit (999 before
SQLite 3.32). A missing dataset path is reported as missing, with the path.

`benchpack registry agent-wrap query` emits a JSON array selected from
`agent_wrap_runs`, ordered by pass/fail/interrupted status and wall-clock time.
Filters match normalized status, harness id, provider id, model id, and
thinking level exactly. The command reads SQLite in query-only mode and does
not require source result directories or generated target workspaces to exist.

### `benchpack registry report`

```text
benchpack registry report --db <sqlite-db> [--run-id <id> ...]
benchpack registry report --db <sqlite-db> [--label <label> ...]
```

`benchpack registry report` renders the existing Markdown report shape from
indexed SQLite rows. With no filters, it reports every imported run ordered by
registry id. `--run-id` may be repeated to select specific run ids, and
`--label` may be repeated to select runs by registry label; the two selector
types are mutually exclusive.

The command reads schema version `4` registry data: `result_rows.raw_json`
provides normalized result records, and `runs.hardware_json` plus
`runs.run_metadata_json` provide report-facing host and user-supplied runtime
metadata when they were indexed. It reuses the normal report renderer, so row
counts, scoring counts, median wall time, TTFT, prefill TPS, decode TPS, total
TPS, token medians, cache rows, warnings, and `prefill parity` status follow
the same rules as `benchpack report` and `benchpack compare`.

The registry report is intentionally a snapshot report over indexed compact
data, not an artifact reader. It does not require the canonical result
directories to exist, and it does not read `raw/`, workspaces, task logs,
verifier artifacts, patch files, or model-call logs. Because those artifact
files are not in the SQLite registry, external-agent model-call summaries are
omitted from registry-backed reports and repo-task patch byte counts render as
unknown. Use directory-backed `benchpack report` when artifact-backed
model-call or patch-size summaries are required.

### `benchpack registry site`

```text
benchpack registry site --db <sqlite-db> --out <site-dir> [--force]
benchpack registry site --db <sqlite-db> --out <site-dir> [--run-id <id> ...]
benchpack registry site --db <sqlite-db> --out <site-dir> [--label <label> ...]
```

`benchpack registry site` creates a static read-only snapshot from indexed
SQLite registry rows. With no selectors, it includes every imported run ordered
by registry id. `--run-id` and `--label` mirror the registry report selectors
and are mutually exclusive.

The output directory contains:

- `index.html`, a local browser view with dense run tables, a comparison matrix
  of per-run/per-case median latency, throughput, token, and scoring fields,
  case-metric coverage tables, imported agent-wrap one-shot rows when present,
  browser-side filters for pack, case, canonical host, runtime, canonical base
  model, quantization, outcome, target, harness, provider, thinking level, and
  table type. Filter state is loaded from and written to URL query parameters,
  and the page includes copyable quick links for the Django Resume one-shot
  results. The one-shot table renders explicit pass/fail/interrupted outcome
  badges and a visible outcome summary. Selecting a specific table disables
  and clears facets that do not exist for that dataset, preventing agent-only
  target/outcome filters from being combined with benchpack-only host/runtime/
  pack filters. With all tables selected, choosing a benchpack-only facet
  clears active agent-only facets and vice versa; the last domain-specific
  filter wins. Conflicting query parameters are normalized the same way on
  page load; only values accepted by their controls participate, duplicate
  parameters use the final accepted value, and stale values cannot preserve an
  impossible cross-dataset intersection;
- `report.md`, the same registry-backed Markdown report produced through the
  existing report renderer and linked from the HTML as a raw, portable
  artifact rather than duplicated inline;
- `snapshot.json`, a machine-readable static snapshot with schema version `1`,
  the registry schema version, generation time, source database name, compact
  run metadata, comparison-matrix rows, case-metric rows, imported
  `agent_wrap_runs`, and the report path.
  Comparison-matrix and case-metric entries include the registry `run_id` so
  consumers can join them back to `runs` even when run labels collide.
  Case-metric entries also include compact host, runtime, and model metadata
  copied from the indexed run row so static review tools can apply the same
  filters without opening the SQLite database. Host and model objects expose
  additive `identity` / `display` fields (plus `platform_display` for hosts),
  while original labels, hostnames, platform values, and model ids remain
  available as provenance. This is an additive extension;
  `snapshot.json` `schema_version` remains `1` because no existing field shape
  changed.

The static site reads schema version `4` registry data only. Schema version `4`
stores normalized host and base-model identities beside the original source
values. Import prefers explicit run-metadata identities, derives readable host
labels from captured chip/model/memory fields, and applies maintained
base-model alias normalization for historical model identifiers. It does not
conflate quantization with model identity. The site uses compact `runs`,
`result_rows`, `result_case_stats`, and `agent_wrap_runs` data and does
not require source result directories to exist. It does not read raw payloads,
workspaces, task logs, verifier artifacts, patch files, or model-call logs; it
does not mutate the database or source results; and it does not contact
endpoints. Existing output directories are refused unless `--force` is
provided. Output must be separate from the source database and every indexed
result directory, including unselected runs and agent-wrap artifact paths.
Recorded source paths must be absent or accessible for filesystem identity
checks; uncheckable paths fail closed before publication, even for unselected
runs or fresh output. Relative agent-wrap provenance paths are interpreted from the export process
working directory; paths in other checkouts should be recorded as absolute. Symlink
output directories are refused. All three files are generated in a sibling
staging directory. Export syncs the staged files and their directory before
publication. Replacement renames the old output to a backup. After promoting
the staged site, export syncs the output's parent before removing the backup.
If this sync fails, export reports that the new site is visible with uncertain
durability and names the retained backup if there was a previous site. Write
and staging sync errors leave the old output intact. A promotion error triggers
restoration. If restoration
also fails, the error names the retained backup for manual recovery. Temporary
staging cleanup is best-effort and cannot mask the publication outcome. A
backup-removal failure reports that the new site is published and names the
leftover backup. This is rollback for reported filesystem errors, not a
crash-atomic guarantee. Publishers of the same output are serialized by a
nonblocking exclusive OS lock (`flock`) on
`<parent>/.<name>.benchpack-publish.lock`, keyed by the resolved parent and
output name. The lock is held from the locked existence re-check through
staging, swap, rollback and backup cleanup; a second concurrent publisher fails
immediately with "being published by another process" without touching the
output. The kernel releases the lock when the holder exits, even when killed.
Lock admission opens nonblocking without following a symlink, requires a
single-link regular inode, and rechecks that the stable name still identifies
the held inode after acquisition. Unsafe or exchanged locks fail before staging
or output mutation. Serialize writers and never exchange a live lock file;
these checks are not isolation against hostile same-user directory mutation.
The lock file is left in place, and backups abandoned by a killed publisher are
never removed or restored automatically; recover them explicitly. Unlock and
close are both attempted. Release failures preserve an existing publication or
rollback exception, adding fixed `publication lock unlock failed` /
`publication lock close failed` notes; a release-only failure still fails the
operation as a registry error and may follow a complete visible publication.
`benchpack registry bundle create` and `benchpack registry site` append these
notes to their error message.

### `benchpack registry bundle`

```text
benchpack registry bundle create --out <bundle-dir> [--provenance <label>] [--force] <result-dir> [<result-dir> ...]
benchpack registry bundle validate <bundle-dir>
benchpack registry bundle import --db <sqlite-db> <bundle-dir> [<bundle-dir> ...]
```

`benchpack registry bundle create` builds a compact directory bundle for
offline public sharing. It reads and validates the supplied result directories
with the same row and optional metadata checks used by registry import, then
writes a new bundle directory containing `benchpack-bundle.json` plus one
`runs/run-NNN-<label>/` directory per input. The bundle manifest schema version
is `1`. The output path must be disjoint from all source result directories:
the runner rejects both "bundle inside source" and "source inside bundle"
layouts before honoring `--force`. Creation builds and validates an owned sibling
staging directory before publication. Forced replacement retains the old bundle
until that validation succeeds and restores it if publication fails. If rollback
fails, the error reports the retained backup path. Only owned staging and backup
paths are cleaned. Concurrent `bundle create` runs for the same output are
serialized by the same publication lock as `registry site`: the second writer
fails with "being published by another process" before creating staging or
touching the output.

Source artifacts are copied through one descriptor each: the relative path is
walked from the source result directory component by component with
`O_NOFOLLOW`, `.`/`..`/empty components are refused, and only a verified
regular file is copied (at most `MAX_BUNDLE_FILE_BYTES`). Bundle bytes, sizes,
digests and secret scanning all use that copied snapshot. A source or ancestor
that is a symlink, or that is replaced by one before the copy, is never
followed: optional artifacts are listed as `missing-or-unsafe` omitted artifacts
without a digest, and an unsafe `run.jsonl` fails creation without publishing.

The copied files are limited to compact report-facing artifacts:

- `run.jsonl`;
- optional `hardware.json`;
- optional `run-metadata.json`;
- referenced `patch/.../*.diff` files, so repo-task outcome summaries can
  still distinguish empty and non-empty workspace diffs;
- optional `task/.../*.model-calls.jsonl` files only when every non-empty line
  uses the documented allowlisted safe model-call telemetry shape.

The bundle omits raw request/response payloads, workspaces, normal task logs,
verifier artifacts, and unsafe model-call logs by default. When an omitted
artifact is an existing regular file safely below the result directory, the
manifest records its relative path, omission reason, byte count, and SHA-256.
Workspace directories are omitted without reading their contents. The manifest
does not store canonical local absolute result-directory paths; it stores only
the input directory name as a source label, bundle-relative file paths, file
sizes, hashes, row counts, and the `run.jsonl` hash.

`--provenance` must be one of `self-reported`, `operator-curated`, or
`independently-reproduced`; the default is `self-reported`. The label is
informational but mandatory in the manifest so public review and website
staging can distinguish untrusted self-reports from curated or independently
reproduced evidence.

Bundle creation copies each included file once into private staging, then scans
and hashes those copied bytes and scans the generated manifest. Per-run row
counts and digests are derived from that same staged snapshot, without rereading
mutable source files to certify copied evidence. Artifact references and omission
lists come from the copied rows, and included model-call logs must still pass
the telemetry allowlist after copying. It fails before leaving a partial
bundle when obvious bearer tokens, secret-looking JSON fields, credentialed
URLs, tokenized query strings, or non-UTF-8 text in copied compact artifacts are
detected. Secret-looking JSON fields and environment-style assignments are
matched by key case-insensitively, including prefixed keys: a JSON string field
whose key contains `api_key`/`apikey`, `secret`, `password`, `passwd`,
`credential`, a singular `token`, or ends in `authorization` (`OPENAI_API_KEY`, `HF_TOKEN`,
`client_secret`, `access_token`) is rejected when its value is a single word of
at least 8 characters, and so is an upper-case `KEY=value` assignment such as
`HF_TOKEN=hf_...`. The exact keys `api_key`, `token`, `secret`, `password` and
`authorization` are rejected for any string value of at least 8 characters.
Token-accounting keys (`prompt_tokens`, `tokenizer`, `token_budget_field`,
`totalTokenCount`), values containing whitespace once JSON-decoded, and
placeholder values starting with `$`, `<` or `{` are not flagged. Quoted
assignments (`HF_TOKEN='hf_...'`) are flagged like unquoted ones. This is not a complete public upload trust policy; authenticated
upload, deeper secret scanning, moderation, and object-storage handling remain
later work.

`benchpack registry bundle validate` checks the manifest offline, verifies all
listed file hashes and sizes, binds each file to its declared run directory,
rejects duplicate run directories and file paths, and requires exactly one
`run-jsonl` role plus one matching role for each present optional metadata file.
Per-run row counts and `run_jsonl_sha256` must match the bundled evidence.
It revalidates bundled `run.jsonl` rows and optional
metadata, rejects unlisted files, rejects bundled `raw/`, `workspace/`, or
`verify/` files, and applies the same conservative decode and secret scan. It
does not contact endpoints, run packs, import SQLite, mutate benchmark result
directories, or require network access.

`benchpack registry bundle import --db <sqlite-db> <bundle-dir>...` validates
each compact bundle with the same offline manifest, hash, secret-scan, row, and
metadata checks before opening the SQLite database. After all bundle inputs
validate, it imports the bundled `runs/run-NNN-<label>/` directories through
the normal registry indexing path. Registry labels come from the bundle
manifest's original run labels, while the registry identity key is the bundled
run directory path. The command writes only the requested SQLite database. It
does not contact endpoints, run packs, mutate bundle contents, require source
result directories, read omitted raw/workspace/task/verify artifacts, or create
hosted submission state.

## Hosted Registry Service Direction

The preferred hosted consumption path is a Django service that reuses the
compact bundle and registry validation contracts above. The hosted service is
responsible for authenticated ingestion, quarantine/review state, operator
approval, public browse pages, and read-only APIs for approved compact data.
It must not publish raw payloads, workspaces, task logs, verifier artifacts,
credentials, private prompts, or arbitrary unlisted bundle files.

The first hosted service should use SQLite for application state, with the
database file stored in a persistent server-side path that is not deleted by
source deployment. PostgreSQL remains a later migration option, not a
requirement for the first staging service.

The static `benchpack registry site` export remains a local/offline review
surface and possible temporary read-only fallback. It is not the target hosted
architecture for submission and review workflows.

## Result Artifacts

Results are easy to inspect and follow a fixed layout per run:

```text
results/
  2026-04-26-m5-mbp-64gb/
    run.jsonl
    summary.md
    hardware.json
    run-metadata.json
    raw/
      case-001.request.json
      case-001.response.json
```

`hardware.json` is the per-run host metadata file described in
`docs/hardware-targets.md`. `run-metadata.json` is present only when
`benchpack run --run-metadata <json-file>` was supplied. It is a small,
human-readable, user-supplied metadata artifact for runtime/server, model, and
operating-condition notes that the runner does not autodiscover. `summary.md`
includes a compact runtime metadata section when the artifact is supplied.
`summary.md`, `hardware.json`, and intentional small `run-metadata.json` files
are committable; `raw/` is generated and ignored by default.

The common `hardware.json` shape includes `hostname`, `platform`, `os`,
`kernel`, `cpu_model`, `cpu_count`, `ram_mb`, and `gpus`. Platform-specific
fields are optional and nullable when unavailable. On Darwin, current optional
fields include `chip`, `hardware_model`, `hardware_model_name`, and
`hardware_model_identifier`; these are host metadata only and do not add runtime
adapter fields or `run.jsonl` row fields.

Raw request/response names preserve the legacy shape when a pack has exactly one
measured repetition:

```text
raw/<case>.request.json
raw/<case>.response.json
```

When `defaults.repetitions > 1`, measured executions use stable 1-based
suffixes to avoid overwrites:

```text
raw/<case>.rep-001.request.json
raw/<case>.rep-001.response.json
raw/<case>.rep-002.request.json
raw/<case>.rep-002.response.json
```

Warmup executions use separate names that cannot collide with measured runs:

```text
raw/<case>.warmup-001.request.json
raw/<case>.warmup-001.response.json
```

`summary.md` contains one row per measured record. For repeated cases the case
cell is displayed as `<case>#<repetition>` so rows remain distinguishable without
changing the summary table columns. Single-repetition summaries keep the legacy
case label. When repo-task rows include `repo_task`, `summary.md` also includes
the same report-only `Repo-Task Outcomes` table used by `benchpack report`.

Generated result directories are ignored by default. Curated `summary.md`,
`hardware.json`, `run-metadata.json`, and small `run.jsonl` files may be
committed only when intentionally force-added for a run-log entry.

## MVP

The first useful version is complete when it can:

1. Run `smoke-chat` against an OpenAI-compatible endpoint.
2. Run `smoke-chat` against Ollama via `/api/generate`.
3. Run a prompt-only coding-agent-shaped case derived from
   `desktop-django-starter`.
4. Write raw request/response artifacts and a summary table.
5. Record hardware and runtime metadata.
6. Run on macOS and a Linux CUDA host without changing benchmark pack contents.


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

## OpenAI-compatible streaming completion

The text streaming adapter requires an SSE `data: [DONE]` marker; EOF alone
is a failed response, even after a finish-reason chunk. Usage-only events
before the marker are retained. JSON events must be objects with an optional
choices array containing at most one object, object deltas, and string or null
content. Each explicit choice index must be the exact integer 0 (never bool,
float, string or null). A singleton without an index is treated as index 0 for
local-server compatibility, including when mixed with explicit index-0 events.
Multiple choices, including duplicate index 0, are refused before retaining any
text from that event. This single-answer request cannot switch answer identity.
Explicit null choices or deltas are rejected. Optional
usage is an object with nonnegative integer token counts. Structured error
events and malformed shapes fail that case without interrupting later cases.
Failed output is empty for scoring; assembled partial text, chunks and the
invalid/error payload (up to 2000 characters for undecodable JSON) remain in the raw response for diagnostics.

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

## Reporter persistence failures

The reporter requires exclusive ownership of `run.jsonl`. Serialization precedes
mutation. Summaries advance after a complete append, a successful file sync
and descriptor cleanup. The first receipt for a file also requires a sync of
its containing directory. Before acknowledging an append, the reporter checks
that `run.jsonl` still names the file it wrote; if not, the error notes that
the append landed in an exchanged stream. Later appends and summary
publication require that same device and inode at the run path. If the file
is missing or replaced, start a fresh reporter in a new output directory.
Write or stream wrapper failures attempt to restore and sync the previous
file length while the append descriptor is open. If either rollback step
fails, the original append error carries a recovery note and the reporter
refuses further appends and summaries. Inspect the retained file and start a
fresh reporter in a new output directory after a failed rollback, append sync,
or post-append descriptor close.

## Hardware evidence failures

Hardware evidence is best-effort: malformed numeric values and decoding failures
leave affected fields unavailable without discarding other valid sources.

## Failed workspace preparation

Repo-task copies are built in an exclusively allocated sibling staging directory.
Only after copying succeeds does the preparer reserve the deterministic destination
with exclusive directory creation and rename the complete copy into it on the
supported POSIX platforms (macOS/Linux). Existing
entries (including dangling symlinks), or entries created during copying, are
refused. Serialize publication and do not rename run-output directories during it.
Copy failures leave the final path absent, so the same repetition can be retried.
Failures retain staging and report its path rather than recursively deleting it;
a failed rename also retains the empty destination reservation for inspection.

## Hardware evidence publication

The reporter serializes `hardware.json` as strict JSON before creating an
exclusive sibling UTF-8 temporary file, then atomically replaces the final
artifact after closing that file. Nonfinite numbers at any depth cause a CLI
error right after hardware collection, before output creation or model calls;
the reporter applies the same check before hardware publication. Serialization, write, or replacement failure
preserves any previous complete hardware artifact (or leaves the final path
absent) and leaves completed `run.jsonl` records unchanged. Only a temporary
file created by this call is removed on failure. Existing file permissions are
retained and new files honor the process umask. Successful publication syncs the
file and its containing directory. A post-replacement directory-sync error
retains the visible complete artifact and reports uncertain durability. This
does not guarantee durability of the entire
run or of newly created ancestor directories after power loss.

## Imported result and model-call admission

Registry import validates all result rows before database creation or mutation.
Stored token counts are nonnegative signed-64-bit integers, repetitions are
positive signed-64-bit integers, and verifier exit codes retain signed-64-bit
semantics. Metrics must convert to finite floats. Present corrupt hardware JSON
(including invalid UTF-8 or decoder numeric limits) fails with `RegistryError`;
absent hardware metadata remains optional.

Optional external-agent model-call logs are streamed with limits of 16 MiB per
file, 64 KiB per physical line (including its line ending), and 10,000 nonblank
rows per file. Limit failures raise `ModelCallLogError`; malformed JSON and
unrepresentable durations count as invalid rows. Existing safe-field allowlists
and summaries remain unchanged. Split larger historical logs before reporting.

## Pack and result-reader preflight

Pack workload versions must be nonblank strings, with no semantic-version
requirement. Case kinds are the string allowlist `chat`, `completion`,
`repo-task`, and `replay`, defaulting to `chat`. The `completion` and `replay`
legacy declarations retain their existing behavior; admission does not add
new execution paths. Invalid manifest I/O/UTF-8/TOML and prompt-file reads
raise `PackError` subclasses; `benchpack run` converts them to controlled
nonzero preflight exits before preparing output or making model calls.

The shared `run.jsonl` reader admits at most 1 MiB per physical line including
line endings, 64 MiB actual bytes per run including blank lines, and 100,000
retained result records. Limits are checked incrementally before parsing or
appending excess input. I/O, encoding and JSON decoder errors are `CompareError`;
registry/bundle preflight preserves validate-before-database behavior. Larger
historical runs must be split into separate result directories.

### Registry ingestion ownership and work limits

Identity backfills run atomically only when the persisted identity revision is
missing or older (an older client refuses registries with a newer revision); ordinary current imports preserve historical rows.
Agent-wrap datasets require a nonblank `generated_from` string without surrounding
whitespace. Reimporting that identity replaces its label set. Another identity
cannot overwrite its labels; reconcile legacy unowned rows explicitly.
Bundle validation/import admits 100 runs, 100,000 records and 64 MiB total
`run.jsonl` bytes, shared across bundles in one invocation and checked during
streaming reads before SQLite mutation. Per-run limits remain in force. Each
listed bundle file is size-checked before hashing or scanning (64 MiB per file,
256 MiB of listed files per invocation, 16 MiB manifest).

### Verifier JSON admission and publication

Optional verifier JSON is read from one no-follow regular descriptor within
1 MiB, including growth during reads. Missing output is allowed. Refused files
(including FIFOs, symlinks and files mutated in place during the read) yield
`supplemental_error: read_error`; malformed,
non-object, nonfinite, invalid UTF-8 or excessively nested/numeric JSON yields
`invalid_json`. Supplemental refusal does not change the exit-code verdict.
The runner serializes authoritative fields first, writes and fsyncs an exclusive
sibling, then atomically replaces the JSON path. Failure before replacement
preserves previous evidence and removes only the owned temporary file.

### Fixture preparation work allowance

Before allocating output, repo-task fixture inspection admits at most 20,000
entries (including root directories and preserved links) and 512 MiB of regular
file bytes across workspace and baseline together. An iterative tree scan refuses
special files and escaping/absolute symlinks. Copying enforces the same shared
allowance against actual bytes and entries, including source growth; links are
preserved rather than expanded. Baselines copy the published workspace.
Refusal prevents model/harness launch, preserves source/foreign destinations,
and names retained owned staging, workspace and partial baseline paths. Remove
reported partials manually before retrying a reserved destination.

### Pack input admission

Pack loading reads regular files through bounded descriptors before decoding:
1 MiB per manifest/schema and 4 MiB per prompt/text fixture. A shared 16 MiB
allowance counts the manifest, every schema/prompt/fixture read (including each
repeated use), inline prompt copies and fixture delimiter bytes. Growth during
a read cannot exceed the allowance; known oversized files fail before reading
payload bytes. Special files fail without waiting for writers. Pack input
refusal uses the role's existing PackError family before output creation or
adapter/verifier execution. Admitted prompt contents/delimiters stay unchanged.
Schema JSON rejects duplicate members at every object level, with a fixed
diagnostic that does not echo schema data; model-output scoring is unchanged.

### Harness workspace admission limits

Workspace helper operations walk opened directories without following replacement
links. Existing internal symlinks to files remain readable and writable; deletion
removes the link entry. Directory inventories do not traverse directory symlinks.
Text reads admit only regular files and at most 16 MiB of actual bytes, including
growth after open. The device, inode, size and nanosecond mtime and ctime must
match before and after reading and at the resolved file name in the opened
parent directory. Detected writes, replacements and removals raise `TaskError`.

Each inventory visits at most 100,000 entries of any kind and descends at most
64 directory levels below the workspace root, including when opening the parent
of a resolved file target. Exceeding either limit raises
`TaskError` without returning a partial tuple. Output ordering remains
deterministic. Directories below the workspace root must be real
directories and symlink roots are refused; links among the root's own ancestors
(for example macOS `/tmp` -> `/private/tmp` or a linked home) are trusted and
resolved once. Runner-owned task logs apply the same no-follow walk below the
run output directory; an external-agent context file's own parent directory
must not be a link.

Full-file replacements encode UTF-8 before opening output, stage bytes in an
exclusive sibling file, flush, preserve existing regular-file permissions and
atomically replace the destination. Failures before publication preserve source
bytes; an admission failure after publication is a runner error and never claims
an unchanged workspace. The two `git apply` checks and final apply share one
monotonic task timeout. Expiry before apply leaves the workspace unchanged; an
apply timeout retains the existing potentially-partial-edit runner failure.

Task stdout/stderr destinations must be regular files or absent. Both are
admitted before mutation and published atomically relative to an opened task
output directory; parent/final symlinks fail as runner errors. The pair is not a
transaction: if the second stream fails, the error names already-published logs
and no success record is returned. External-agent context JSON is serialized
before filesystem effects and published from an owned sibling temporary. Readers
see a complete old or new generation. Failures before replacement preserve the
previous file; post-replacement directory-sync failures retain new bytes and
report published-but-uncertain durability, including the affected log filename.

Reports deduplicate `run.jsonl` inputs by canonical file identity (including
symlink and hard-link aliases), retaining the first input's label and path.
A report or comparison admits at most 1,000 supplied run references, including
aliases and repeats. The loader checks this limit before opening any result
files and then deduplicates by descriptor identity.
A report admits at most 100 unique runs, 64 MiB of actual JSONL bytes and 100,000
records in total; per-run limits still apply. Remaining byte/record allowances
are passed into the bounded reader, so over-budget inputs are rejected during
loading rather than retained first. Split larger reports into separate groups.

Exceptional external-harness exits, including `KeyboardInterrupt`, decoding and
collection errors, terminate the owned process group, escalate to kill and reap
the leader with bounded waits, then close captured streams. Cleanup preserves
the original exception and attaches cleanup errors as notes. Descendants are
signalled using the session's original process-group id even if its leader has
already exited. The OS reaps orphaned descendants; the runner reaps its own child.

### Finite medians and repetition parity

Shared comparison medians use overflow-safe averaging of the two central finite
samples. A nonrepresentable aggregate is unavailable. This applies to compare,
report and registry summaries. Prefill parity requires matching pack versions
for the case across runs, complete homogeneous prompt and cache counts within
every run/case, and equal counts across runs. Mixed repetitions yield
`prompt-mixed` or `cache-mixed`, even when medians match; reordering repetitions
cannot establish parity. Status priority is missing-case, no-success,
pack-version-diff, prompt-missing, prompt-mixed, prompt-diff, cache-missing,
cache-mixed, cache-diff, comparable. Unknown or mixed regimes suppress prefill speed and produce warnings.

### Unambiguous opened result ingestion

Every JSON object in `run.jsonl`, including extension objects, must have unique
member names. Duplicate members produce `CompareError` (registry import wraps
this as `RegistryError`) before mutation. Open the final result file with
no-follow/nonblocking flags and require an opened regular descriptor before any
reads. FIFO/device/link replacements fail promptly. The result directory itself
may be an alias; the final file may not be a symlink. Existing bounded reads and
UTF-8/error contracts apply to this same descriptor.

### Runtime metadata JSON and reporter write ownership

`--run-metadata` rejects duplicate members recursively and accepts only finite
JSON numbers throughout known sections and extension trees. Object keys and
string values at every depth must contain only Unicode scalar values, including
when the input uses JSON escapes. Decoder integer limits, invalid JSON values
and serialization failures become `RunMetadataError` before output creation or
adapter/harness calls. Normalized metadata is serialized with `allow_nan=False`
and valid extension objects roundtrip.

Python callers must supply string keys in every metadata dictionary, including
objects inside extension arrays. Before JSON serialization, validation checks
those keys and limits the expanded tree to 100,000 value occurrences and a
depth of 64 (root at depth zero). Shared subtrees count on every reference.
Violations raise `RunMetadataError` before staging, preserving existing metadata.

The standalone `write_run_metadata` helper accepts an absent destination or
an existing regular file. It checks the destination entry without following
symlinks before staging, and raises `RunMetadataError` for symlinks, directories,
and other special files. It copies permission bits only from regular files.
If publication and staging cleanup both fail, the helper re-raises the
publication exception with a cleanup note. A cleanup-only error is raised
directly and can follow successful publication.

`benchpack run --out` must name a real directory: a symlinked output directory
is refused before any output is created (ancestors may still be links). The
reporter binds its output directory identity at construction and verifies
that identity on every write after harness execution. It uses no-follow,
nonblocking regular descriptors for `run.jsonl`; multiply linked append targets
are refused. Hardware, metadata and summary destinations must be absent or
regular files, with no final symlinks; publication uses exclusive sibling
staging and descriptor-relative atomic replacement. Parent directory exchanges
are refused. Existing regular-file modes survive replacement, and new files
follow the process umask. Raw adapter/harness artifacts retain their own contracts.
These boundaries protect parent-owned writes, not arbitrary same-user child
filesystem activity. Serialize runs to each output tree.

Summary content is fully serialized before staging. Write, short-write, flush,
close or replace failures leave the last successful summary intact and remove
only the owned temporary. A successful retry summarizes the reporter's persisted
rows. Successful sidecar/summary/context publication fsyncs the staged file before
replacement and the admitted containing directory afterward. A file-sync failure
preserves the previous artifact; a directory-sync failure reports an already
published, durability-uncertain outcome and retains the complete visible file.
Inspect/retry in the same owned directory; never delete or roll back that evidence
on this error. Unsupported directory sync is also reported as uncertain. This
is not a multi-file transaction or a crash durability guarantee for the entire
run (including newly created ancestor directories).

An append failure compensates with `ftruncate` on the same open descriptor,
without reopening a pathname. The primary append exception is re-raised; a
failed compensation adds bounded recovery context and marks the reporter stream
uncertain. After a complete append, the reporter fsyncs the file and, on the
first receipt for that file identity, its containing directory. Sync and
descriptor close failures retain the complete row, mark the stream uncertain,
and add recovery context. An uncertain row stays out of memory and the
reporter refuses subsequent appends and summary writes.
Preserve and inspect `run.jsonl` and start a fresh output directory.

## Unambiguous scoring and bounded diagnostics

Model-output JSON rejects duplicate members recursively, including equal duplicates.
NaN, infinities and overflowing floats remain invalid. JSON-schema failures retain the
original outcome and raw evidence, but render bounded value/key/container previews and
an explicit `[truncated]` marker. Each error is at most 1024 UTF-8 bytes; ordinary
first-mismatch locations remain readable.

## Hardware probe resource ownership

Hardware probes run with `LC_ALL=C` in the child environment for stable labels.
They drain stdout and stderr under a combined 64 KiB byte ceiling and discard
stderr bytes without decoding them. Excess output, invalid UTF-8 on stdout,
nonzero exit or deadline expiry makes the probe unavailable, and partial output
never establishes identity. On POSIX each probe owns a new process group.
After success, timeout or collection failure, cleanup attempts to kill the
group (including pipe-holding descendants), close the selector and both pipes,
and reap the leader with a wait of up to 0.25 seconds. A close error leaves the
probe result intact and cleanup continues with the remaining handles and child
wait. Hardware metadata commands share a 10-second monotonic deadline, and
resource sampling has a 5-second deadline. A probe is never started after the
collector budget expires. Escaped sessions are outside process-group ownership.

Linux distribution detection accepts up to 64 KiB of UTF-8 data from a stable
regular `/etc/os-release` target and supports the standard symlink layout.
Missing, unreadable, nonregular, oversized, changing or invalid UTF-8 evidence
leaves `distro` unavailable (`null`). CPU, memory and GPU evidence is evaluated
independently.

## Comparable successful metric populations

Compare/report refuse differing adapter or model identities within one run, and
differing versions of the same pack, before aggregation. A supplied `pack` must
be an object, and a supplied `pack.id` must be a nonblank string. Rows without
a `pack` or `pack.id` retain their unlabeled legacy identity. Separate
runtimes or pack versions into separate result directories. Registry import
continues to retain mixed sources and their row identities, but registry reports
and static site export (which includes a report) refuse them before publication.
Each record must have a nonblank string `case`, including legacy rows without
a pack ID. Case grouping rejects missing, nontext or blank case IDs before
aggregation. The diagnostic names the source run and the 1-based record number
(blank JSONL lines do not count as records).
Performance/token medians and prompt/cache coverage use only rows with `ok: true`;
total, successful and failed
row counts remain visible. Scoring correctness is independent of transport completion.
All-failed groups have unavailable performance and cannot establish prefill parity
(`no-success`).

## Comparison metric and input admission

The shared `run.jsonl` reader rejects duplicate object members, nonfinite
constants (`NaN`, `Infinity`, `-Infinity`) and floating-point literals with
overflowing exponents at every depth, including extension fields. These decode
errors and Python's JSON integer digit limit stop admission before metric
aggregation. The parse diagnostic names the file and 1-based physical line.

Compare/report metrics require finite nonnegative timing/rate values and exact
nonnegative token counts (integral floats accepted, booleans refused). Invalid
supplied values are unavailable and generate one bounded aggregate warning in both
renderers; valid zero remains evidence. Each non-null `timing` or `tokens`
section that is not an object counts as one invalid sample. Missing and null
sections contribute no warning. Both CLIs share cumulative admission: 100
distinct opened run files, 64 MiB actual JSONL bytes and 100,000 records, with the
existing per-line limit. Opened descriptor identity deduplicates directory
aliases and hardlinked files when their size and nanosecond mtime/ctime agree
with the snapshot used to read the first reference. Both CLIs reject the input
set when a later reference to the same inode differs in any of these fields.
Limits apply before admitting excess records or another run.
Compare requires at least two distinct runs after deduplication.
Compare and report qualify repeated directory basenames with the immediate
parent name when available. If these labels still collide, the renderers
assign numbered suffixes such as `#1` in input order, skipping all initial
labels and any suffix already assigned.

### Candidate execution and memory evidence

The cluster scorer drains stdout/stderr while the candidate runs and retains at
most 64 KiB per stream. Each candidate runs in a new POSIX process group; the
scorer kills remaining group members and reaps the leader on completion, timeout
or interruption, with a bounded cleanup wait. SIGTERM or SIGHUP to the scorer
(for example from the outer verifier timeout) records a stop request: a running
candidate is retired through the same cleanup, then the scorer exits with
status 128 + signal number.
Each sample drains up to 1 MiB per output stream. This is lifecycle ownership, not
a security sandbox; candidates must not detach from the owned group.

`system_metrics.memory_scope = "owned_process_group_sampled_rss"` identifies the
sum of RSS sampled across the owned group via psutil. Shared resident pages may
be counted for each process. `memory_samples` records successful observations;
`memory_complete` requires nonzero evidence and no failed observations. Missing
accounting permissions, all-missed/zero observations or sampling failures yield
null `peak_rss_mb` and an unavailable combined score (`value: null`), never zero
memory evidence. Normal exits are not failed observations: a group member that
exits during a sample is skipped, and a sample that finds no member because the
leader just exited ends the run. Sampling may miss brief allocation peaks. Historical scores
using only the leader PID have a different scope and must not be compared as
though the memory methodology were unchanged. Candidate `program_metrics`
remain self-reported and separate from independently observed system metrics.

### Candidate file admission

Predictions and optional metrics are opened once with no-follow, nonblocking
regular-file admission. Reads reject changes to the opened file's size or
metadata. Each CSV is limited to 16 MiB and 100,000 rows; metrics.json to 64 KiB.
One run shares 32 MiB and 200,000 CSV rows across all candidate evidence.
Exact-limit files are admitted. Headers and row widths must match the schema;
errors retain only bounded row diagnostics, never candidate file contents.

Optional metrics require unique JSON members at every depth and finite numbers
(including exponent overflow rejection). At most 128 top-level fields are
accepted, with keys up to 128 UTF-8 bytes and scalar strings up to 4096 bytes;
invalid Unicode scalar strings are refused. Only scalar extensions are retained.
Missing metrics are optional; present but malformed metrics invalidate evidence.

### Precision/recall methodology

The scorer sorts pair scores once, then accumulates confusion counts in a single
sweep over equal-score threshold groups (O(n log n) time, O(n) retained rows).
Threshold rows retain the `score >= threshold` convention. Average precision is
noninterpolated: sum each group's recall increment times precision after the
whole group is admitted. A positive and a negative tied at the same score have
AP 0.5 in either CSV order. AP is zero with no positives. The best-hidden row
maximizes the exact F1 ratio from the confusion counts and takes the highest
threshold on exact ties. Every row's F1 is that ratio rounded half-even to six
decimal places from its exact value (as are the other published count ratios),
so equal ratios publish equal F1. Thresholds keep full precision in the
best-hidden JSON and round-trip in the curve CSV, so applying a published
cutoff reproduces its counts. Older
per-item AP can differ for tied scores and must be identified accordingly.

### Valid quality evidence and result publication

Hidden product-offer pair labels must be exactly `0` or `1`. Each eval pair
must link two distinct test offers. Reversed rows are allowed under distinct
pair IDs. The scorer reports an invalid fixture row before launching the
candidate.

All prediction schema, coverage and optional-metrics errors are collected before
quality calculation. Invalid evidence fails with bounded `prediction_errors`,
null `metrics`/`pr_curve` and an unavailable combined score. Measured program and
system execution data remain available. Complete but wrong predictions receive
normal numeric quality scores, including genuine low scores.

The scorer syncs both staged files before publication. It installs the immutable
curve and syncs the output directory before atomically replacing the JSON with
a reference to that exact generation. It syncs the output directory again after
the result rename. A failure before the final rename preserves the previous
JSON and its curve. If an interruption is reported after the rename, the
published JSON still has a readable curve. Installed curves are retained,
including complete generations left unreferenced by an interrupted
publication. The `pr_curve.path` field
stores the curve filename relative to the result JSON directory. Consumers
also accept legacy absolute references. A final directory sync failure reports
a visible result with uncertain durability. Outer verifier normalization
preserves the generation reference.

### Billiger fixture rebuilding

Positive pairs are sampled uniformly without replacement from the range of
within-cluster pair indices. Compact cluster counts plus binary-search unranking
avoid a quadratic tuple pool, even for zero or one requested pair. Seeds remain
reproducible with this algorithm; the RNG sequence intentionally changes versus
the old shuffled pool, so future deliberate fixture regeneration can change
sampled rows for the same seed. No committed dataset is regenerated by this
change. Negative-pair sampling and label/ID contracts are unchanged.

The builder serializes cooperating writers with stable POSIX locks in every
output directory. It serializes and validates all five CSVs plus the report,
stages bytes and backups beside their destinations, then replaces them. Any
catchable publication failure restores the previous generation (or removes newly
created files). Failed compensation retains stages and a recovery manifest with
target and backup paths. Do not remove the retained lock files. Readers must
consume a finished build; multi-file replacement does not provide snapshot reads
during publication or automatic recovery after an uncatchable process/power loss.

### Stable opened result generations

Contained reads/copies and JSONL ingestion compare opened descriptor identity,
size and nanosecond mtime/ctime after reading. In-place mutation fails before
using summaries, hashes or publishing bundles/registry rows. JSONL ingestion
also requires the bytes read to match the opened file's initial size, even if
a premature EOF follows a complete record. Copies require full writes and a
successful buffered close. On failure, they attempt to remove the destination
they created and preserve the original error if close or removal also fails.
Unlink-only ctime/link-count changes from atomic
pathname replacement are allowed when identity, size and mtime stay unchanged.
This metadata fence handles concurrent writers, not adversarial same-user code
that restores timestamps. Hashes and summaries describe the admitted bytes.

### One source generation per registry import

Resolve result-directory aliases once, open the real directory and all present
import inputs before parsing. Read JSONL, hardware and runtime metadata through
those descriptors. Fence every file across the entire admission and fence the
directory entries/identity before database mutation, including optional sidecar
creation/removal. Sidecars must be contained regular files, use unique JSON
members and fit the existing 64 MiB file allowance; runtime metadata retains
its finite JSON/schema checks. Any admission failure leaves the registry unchanged.
Store the validated sidecars in the loaded run; the database phase never reopens
source paths. Later source replacement cannot attach new sidecars to old rows.

The direct-edit and Pi wrappers encode all replacements before mutation, stage
complete bytes, and publish relative to held no-follow parent descriptors. They
refuse symlinks, hardlinked targets and changed source generations. Publication
failure rolls back owned replacements; rollback failure is reported explicitly,
with original `.benchpack-example-*.tmp` backups retained in the affected parent.
Inspect and recover those originals before retrying; a newer concurrent leaf
is never overwritten by rollback.
Executable permissions survive. The local model-call example uses the same
workspace publication boundary (its fixed output file may be new). Serialize
writers: generation checks are not isolation from hostile same-user processes.

Example HTTP calls admit at most 16 MiB of actual response bytes, reading in
64 KiB chunks under one monotonic deadline covering system DNS resolution,
all TCP address attempts, TLS negotiation, request writes and header/body I/O.
At most four daemon resolver jobs may be outstanding per process, with no queue;
a timed-out caller leaves admission with the underlying resolver until it exits.
Saturation fails immediately with `HTTP resolver capacity exceeded`; retry after
resolution recovers. Abandoned resolver jobs never connect or send a request.
Non-200 statuses, including every redirect, fail without reading their bodies.
Requests and credentials therefore remain bound to the configured endpoint;
no redirect hop is followed. Transport failures use fixed diagnostic categories.

Timer cancellation, its bounded 100 ms join, response close, connection close,
and socket shutdown/close are attempted independently. A detached response socket
remains owned. Shutdown stops traffic even if a response stream close fails.
An initiating error or interrupt remains primary, with fixed cleanup notes and
an `example cleanup warning: HTTP retirement unconfirmed` stderr warning.
Cleanup-only faults fail with `HTTP cleanup failed`; an interrupt during cleanup
retains its cancellation identity. Never treat that result as a successful call;
retry in a fresh attempt after investigating resource retirement. Diagnostic
categories contain no response bodies, credentials or cleanup exception text.

Example contexts, HTTP response objects and edit payloads reject duplicate JSON
members at every nesting level, with controlled decode/depth failures. The
OpenAI direct-edit wrapper requires `finish_reason: "stop"` before parsing or
applying edits; missing, length-limited, filtered and unsupported outcomes fail.
Structured upstream errors and explicit response model mismatches also fail.
An absent response model remains compatible with local endpoints, and a dated
snapshot of the requested id (`<model>-YYYY-MM-DD`, as returned for OpenAI
aliases) counts as the requested model.

Failure diagnostics omit raw HTTP error/refusal bodies and failed Pi output.
Only fixed error categories and allowlisted completion reasons enter telemetry;
model summaries are not printed. Sidecars are admitted before the external call,
written to complete private (0600) sibling stages, synced and atomically replaced
through held no-follow parents. Changed directories/leaves are refused; staging
or replace failure preserves prior evidence. A post-publication directory-sync
failure reports uncertain durability of the complete visible file. Telemetry
failure preserves an existing child failure status. Use a new task attempt after
concurrent sidecar changes; do not share a sidecar between writers.

The four model/CLI examples read contexts through no-follow nonblocking regular
file descriptors, with a 16 MiB ceiling, strict UTF-8 and opened-file generation
checks before JSON admission. FIFOs, oversized or changing inputs fail before
external execution. Context open and read errors use the fixed diagnostic
`could not read stable UTF-8 context` and omit raw filesystem error details.
The reader attempts one descriptor close. A close error preserves an existing
admission failure or uses the fixed read diagnostic after a successful read.
Pi reads only contained regular workspace inputs: editable
context is capped at 16 MiB in aggregate; data scans share 64 MiB. CSV previews
retain at most 64 KiB per file and 0–1000 requested data rows plus the header,
while streaming the row count in chunks of at most 64 KiB. Individual physical
lines above 64 KiB are refused; row counts describe physical lines, not quoted
multiline CSV records. Unsupported envelopes fail before spawning Pi.

Codex receives its UTF-8 task prompt through `codex exec ... -` stdin, never in
argv. Both CLI examples use a POSIX owned-process transport with a 32 MiB prompt
ceiling, a combined 16 MiB stdout/stderr ceiling, strict UTF-8 and a finite
`--timeout-s` (default 900 seconds). Partial stdin writes are retried; early
closure before complete delivery fails. Child bodies stay out of diagnostics.
On success, failure, timeout, interrupt, SIGTERM or SIGHUP, the owned process group
is terminated then killed before the unreaped leader identity is released.
On the main thread, cancellation handlers are installed before launch; SIGINT,
SIGTERM and SIGHUP received during acquisition are recorded until the child
handle is owned. Observed cancellation prevents launch. Handler setup failure
also prevents launch and restores installed caller dispositions. Cleanup starts
as soon as a handle is available, and signals during retirement do not interrupt
reaping. Ignored signals remain ignored; SIGINT keeps KeyboardInterrupt semantics.
Retirement grace is 0.1 seconds, reap and final pipe drain each at most 0.5 seconds.
Denied group signals fail cleanup unless a bounded process check confirms only
zombies, including the unreaped leader, in two matching complete group snapshots.
The leader is identified by its pid because it is the session leader and Darwin
reports ESRCH from getpgid for zombies; a zombie whose group cannot be read holds
no resources and is not counted, while live members must expose their group.
The check uses public psutil/OS APIs with at most 4096 inspected process entries
and a shared 0.1-second budget per denied signal. A vanished group is accepted;
unreadable, changing or incomplete membership remains unconfirmed. A sandbox
that denies both group signals and process inspection therefore fails cleanup.
TERM, grace, KILL and reap are attempted independently, preserving the first
failure. No second retirement attempt can signal a group after leader reaping.
Unconfirmed retirement prevents a successful result or edit publication; a fixed
stderr warning also exposes uncertainty when an earlier error or interrupt is
preserved. Stream closure and handler restoration still attempt every resource.
Descendants that deliberately create another session are outside group ownership;
retained pipes still cannot extend the drain deadline. Pi's private prompt
file is removed on every exit, including staging failure and SIGTERM/SIGHUP
anywhere in the wrapper run (signals the caller ignores stay ignored). These CLI examples
require POSIX `waitid`/`WNOWAIT`; unsupported platforms fail before spawn.
