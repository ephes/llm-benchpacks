# Benchpack Format

The `pack` value must be a TOML table, and `cases`, when present, must be an
array of tables (`[[cases]]`). Invalid container shapes fail with `PackError`
during loading, before output preparation or model calls. Manifest I/O, UTF-8
and TOML syntax failures are `PackError`; prompt-file I/O/encoding failures are
`InvalidPromptSourceError`. The run CLI reports these as concise nonzero errors
without a traceback, output creation or backend work.

This is the initial manifest sketch. The schema can change until the first
release.

## Example

```toml
[pack]
id = "smoke-chat"
version = "0.1.0"
description = "Tiny endpoint smoke test"

[defaults]
temperature = 0
max_tokens = 64
stream = true
warmup = 0
repetitions = 1

[[cases]]
id = "capital"
kind = "chat"
prompt = "What is the capital of France? Answer in one sentence."
fixture_refs = ["synthetic-context"]

[[fixtures]]
id = "synthetic-context"
kind = "context"
path = "fixtures/context.md"
description = "Portable synthetic context for future tasks"

[scoring]
mode = "contains"
expected = "Paris"
```

## Fields

`pack.id`
: Stable pack identifier used in result records. Must match the id grammar below.

`pack.version`
: Nonblank string identifying the workload version. Labels need not follow
  semantic versioning and are preserved verbatim. Boolean/numeric versions are
  invalid. Change it when prompts, fixtures, fixture references, or scoring change.

`defaults`
: Request defaults shared by cases.

`defaults.stream`
: When true, adapters that support streaming may use a streaming request path.
  `openai-chat` honors this flag by requesting streamed chat completions and
  measuring TTFT from the first non-empty content delta. When false or absent,
  `openai-chat` keeps the non-streaming request shape. The example above is a
  schema example; individual packs such as `smoke-chat` may leave streaming off
  to preserve non-streaming smoke coverage.

`defaults.warmup`
: Number of unrecorded warmup executions per case. It defaults to `0` when
  absent and must be a non-negative integer. Warmups use the same adapter,
  endpoint, model, prompt, and defaults as measured executions, write raw
  request/response files under `raw/<case>.warmup-NNN.*.json`, and are excluded
  from `run.jsonl`, scoring, and `summary.md`.

`defaults.repetitions`
: Number of measured executions per case. It defaults to `1` when absent and
  must be a positive integer. Each measured execution writes one `run.jsonl`
  record. Packs with `repetitions = 1` use legacy raw file names
  `raw/<case>.request.json` and `raw/<case>.response.json`. Packs with
  `repetitions > 1` use `raw/<case>.rep-NNN.request.json` and
  `raw/<case>.rep-NNN.response.json`, and each record includes a 1-based
  top-level `repetition` field owned by the reporter.

`cases`
: Ordered benchmark cases. Each case `id` must match the id grammar below and
  must be unique within the pack.

`cases[].prompt`
: Inline prompt text for a case; it must be a string. An empty string is valid.
  Inline prompts remain supported for compact smoke and runtime-measurement cases.

`cases[].prompt_file`
: Pack-relative path to a UTF-8 prompt file, for example
  `prompt_file = "prompts/wrap-plan-small.md"`. A case must define exactly one
  prompt source: either `prompt` or `prompt_file`, never both and never neither.
  Prompt files are resolved relative to the pack directory, must not be absolute
  paths, and must resolve inside the pack directory after following symlinks.
  The runner rejects paths that escape the pack directory through `..` traversal
  or symlinks. Loaded file contents become the case prompt at manifest-load time,
  so adapters and result records do not distinguish inline prompts from prompt
  files.

`cases[].fixture_refs`
: Optional list of fixture ids declared in the same pack's top-level
  `[[fixtures]]` inventory. It defaults to an empty list when absent. When
  present, it must be a TOML array of strings; every ref must match the id
  grammar, must point to an existing top-level fixture id in the same pack, and
  must not appear more than once in the same case. Referenced file fixtures are
  appended to the loaded case prompt in `fixture_refs` order with stable
  delimiters. Referenced directory fixtures remain metadata-only. Fixture refs
  do not execute fixtures, mutate repositories, template prompts, change
  adapter request or result schemas, extract patches, or run verifiers. The one
  current exception is `repo-task`: each measured execution copies exactly one
  referenced `kind = "repo"` directory fixture into a run-owned disposable
  workspace under the output directory and captures a deterministic patch from
  the source fixture to that workspace.

`fixtures`
: Optional top-level fixture inventory. Each `[[fixtures]]` entry declares a
  static pack-owned file or directory by `id`, `kind`, `path`, and optional
  `description`. Fixture ids use the same id grammar as packs and cases and
  must be unique within the pack. Fixture paths are source contracts: they must
  be strings, relative to the pack directory, resolve inside the pack after
  following symlinks, exist at manifest-load time, and point to either a file or
  a directory. The runner validates and exposes fixture metadata on loaded
  packs. Referenced file fixtures are read as UTF-8 and appended to
  `Case.prompt`; directory fixtures are not read into prompts. The runner does
  not mutate repositories, execute verifiers, or score from fixtures. For
  `repo-task` measured executions only, it copies one referenced `kind = "repo"`
  directory fixture into a disposable run-owned workspace and captures a
  deterministic prepared-baseline-vs-workspace patch artifact after the adapter call.

`scoring`
: Optional scoring configuration. May appear at pack level as a default and/or
  inline on individual cases as an override. Current executable deterministic
  modes are `none`, `contains`, `regex`, `json-schema`, and `verify-script` for
  measured `repo-task` executions. Other reserved modes still parse as manifest
  values but are not implemented by the scorer. See **Scoring** below.

### Prompt Files

Use `prompt_file` when a prompt is long enough that keeping it in TOML would make
the manifest hard to scan:

```toml
[[cases]]
id = "wrap-plan-small"
kind = "chat"
prompt_file = "prompts/wrap-plan-small.md"
```

Prompt files are static text in the current format. After the base prompt is
loaded from `prompt` or `prompt_file`, referenced file fixtures may be appended
as described below. There is no templating, variable substitution, globbing,
include support, or multi-message loader in this slice.

### Fixtures

Use top-level `[[fixtures]]` entries to declare pack-local static inputs that
future workload slices can consume:

```toml
[[fixtures]]
id = "synthetic-django-app"
kind = "context"
path = "fixtures/synthetic-django-app.md"
description = "Portable synthetic target app description"
```

Directory snapshots use the same manifest shape and can declare `kind = "repo"`:

```toml
[[fixtures]]
id = "synthetic-django-repo"
kind = "repo"
path = "fixtures/synthetic-django-repo"
description = "Compact static synthetic Django source snapshot"
```

Required fields:

- `id`: stable fixture identifier. It must match the id grammar below and be
  unique within the pack.
- `kind`: explicit non-empty fixture type string, such as `context` or `repo`.
- `path`: pack-relative file or directory path.

Optional fields:

- `description`: human-readable description. It defaults to an empty string
  when absent.

The loader resolves `path` relative to the pack directory and rejects absolute
paths, `..` traversal outside the pack, symlink targets outside the pack,
paths that resolve to the pack directory itself, missing paths, and existing
paths that are neither files nor directories. File and directory fixtures are
both allowed so later repo-task work can introduce directory snapshots without
changing this source contract.

Fixture declarations remain available as metadata on loaded packs. Cases may
reference fixtures by id with `fixture_refs`. When a referenced fixture path is
a file, the loader reads it as UTF-8 and appends it to the loaded case prompt.
When a referenced fixture path is a directory, including a repo snapshot, the
loader validates the ref but does not read, execute, or inject the directory
contents. The runner later copies the single `kind = "repo"` directory fixture
only for measured `repo-task` executions.

File fixture prompt assembly uses this stable plain-text shape:

```text
<base prompt>

--- BEGIN FIXTURE <fixture-id> (<fixture-kind>, <pack-relative-path>) ---
<fixture file contents>
--- END FIXTURE <fixture-id> ---
```

Multiple referenced file fixtures are appended in the exact `fixture_refs`
order chosen by the case author. `Case.prompt` is the final assembled prompt
that adapters receive. `Case.raw` preserves the original manifest fields, and
`Case.fixture_refs` preserves the fixture id list.

Fixture assembly does not add prompt templating, variable substitution,
globbing, include support, fixture execution, repository mutation, patch
extraction, verifier execution, adapter schema changes, or result schema
changes. Repository copying is limited to the runner-owned measured repo-task
workspace preparation described below.

### Case Fixture References

Use `fixture_refs` on a case to declare which top-level fixture ids are relevant
to that case:

```toml
[[cases]]
id = "wrap-plan-context"
kind = "chat"
prompt_file = "prompts/wrap-plan-context.md"
fixture_refs = ["synthetic-django-app"]
```

`fixture_refs` defaults to `[]` when omitted. The loader rejects non-array
values, non-string entries, ids that do not match the documented grammar,
duplicate refs within one case, and refs that do not exist in the same pack's
top-level fixture inventory. Top-level `[[fixtures]]` entries may appear before
or after `[[cases]]` in TOML; refs are validated against the loaded inventory.

Changing fixture refs alters the effective prompt for referenced file fixtures,
so pack authors should bump `pack.version`.

## ID Grammar

Pack, case, and fixture ids are used as stable record keys or source
identifiers, and case ids are also used as filesystem path components (e.g.
`raw/<case-id>.request.json`). They must match
`^[A-Za-z0-9][A-Za-z0-9_-]*$`: start with an alphanumeric, then any mix of
alphanumerics, underscore, and hyphen. No dots, slashes, spaces, or empty
strings. The entire identifier must match, including fixture references;
control characters and trailing line breaks are invalid. The runner rejects
manifests that violate this at load time before creating output.

## Case Kinds

`cases[].kind` must be one of the four string values below; omission defaults
to `chat`. Unknown values and nonstrings fail at manifest load time. Existing
`completion` and `replay` declarations remain accepted without expanding their
execution support.

`chat`
: A direct prompt or message list sent to an adapter.

`completion`
: A raw prompt-completion case.

`repo-task`
: Partially implemented case kind for a task that prepares a disposable
  repository workspace and can verify it deterministically. Current runner
  support copies exactly one referenced `kind = "repo"` directory fixture into
  `workspace/<case-id>/rep-NNN/` under the run output directory before each
  measured adapter call, runs an internal task executor after the adapter call,
  and current CLI runs apply the first fenced `diff` or `patch` block from
  model output as a unified diff or explicitly marked full-file replacement
  inside that workspace through the default executor,
  captures a deterministic patch artifact at `patch/<case-id>/rep-NNN.diff`
  after the task phase, writes task logs at
  `task/<case-id>/rep-NNN.stdout.log` and
  `task/<case-id>/rep-NNN.stderr.log`, executes `verify-script` scoring when
  declared, and records workspace metadata, `patch.path`, `task`, `verify`,
  `repo_task`, and top-level `scoring` in the measured `run.jsonl` row.
  Public `external-agent` executions also receive a runner-owned context input
  at `task/<case-id>/rep-NNN.context.json`; that file is not a result row
  field. The context exposes an optional harness-owned model-call JSONL path at
  `task/<case-id>/rep-NNN.model-calls.jsonl`, also outside `run.jsonl`.
  A minimal internal agent-session harness path exists behind the same
  executor boundary for runner-side callers and tests. Current CLI runs use the
  fenced `diff`/`patch` executor by default, and repo-task cases may explicitly
  select that same public compatibility executor with
  `harness = { id = "fenced-patch" }` or route to a runner-owned external
  subprocess with `harness = { id = "external-agent" }` plus
  `BENCHPACK_EXTERNAL_AGENT_ARGV`. That harness table may also declare a narrow
  positive numeric `timeout_s` for the task executor phase. This format does
  not currently add full production external coding-agent integration,
  manifest task commands, retention options,
  repo-task warmups, task environment configuration, pack-level harness
  defaults, or production external agent-harness behavior. Bundled repo-task
  examples currently include `patch-from-failure`, `python-regression-fix`,
  `django-dashboard-regression-fix`, the opt-in project-completion prototype
  `mini-project-completion`, and the opt-in direct-edit external-agent
  `product-offer-matching` pack with Python and Rust matcher cases.

`replay`
: A recorded request sequence.

### `repo-task` Contract

The current `repo-task` implementation prepares disposable measured workspaces,
runs the task phase through an internal executor boundary, applies model output
only through the executor's explicit fenced unified-diff or replacement-file
contract, captures patch artifacts, writes deterministic task stdout/stderr
logs for that task phase, and executes `verify-script` scoring when declared.
Referenced file fixtures still append to `Case.prompt`; referenced non-repo
directory fixtures are rejected for repo-task; the single referenced repo
directory is copied into a run-owned workspace; the measured result record
includes the prepared workspace metadata, `patch.path`, task log artifact
paths, verifier artifact paths, final verifier status, and top-level
`verify-script` scoring. The runner has internal harness paths and one public
external subprocess harness id, but it still does not execute
manifest-declared task commands.

Repo-task cases should use this conservative shape:

```toml
[[cases]]
id = "wrap-repo"
kind = "repo-task"
prompt_file = "prompts/wrap-repo.md"
fixture_refs = ["synthetic-django-repo", "synthetic-django-app"]
scoring = {
  mode = "verify-script",
  script = "verify/wrap-repo.py",
  timeout_s = 30,
  environment = { PYTHONPATH = "src", BENCHPACK_CASE = "wrap-repo" }
}
```

Fields:

- `id`: case id using the normal id grammar.
- `kind`: must be `repo-task`.
- `prompt` or `prompt_file`: task instructions sent to the model or future
  agent harness. The one-prompt-source rule remains the starting point unless a
  later multi-message contract replaces it.
- `fixture_refs`: must identify exactly one primary fixture with
  `kind = "repo"` whose path is a directory. That fixture is the source
  repository snapshot for the disposable workspace. Additional refs, if any,
  must be non-directory file fixtures and remain prompt/context inputs.
- `scoring`: should use `mode = "verify-script"` for deterministic repo-task
  correctness. `contains` and `regex` remain prompt-output scoring modes and
  are not sufficient for repository correctness. `timeout_s` is optional and
  controls only the verifier subprocess timeout. `environment` is optional for
  `verify-script` and controls only the verifier subprocess environment.

The manifest contract intentionally does not define broad generic blobs such as
workspace configuration or `commands` yet. Verifier environment support is
deliberately limited to the effective `verify-script` scoring table. Add
explicit fields only when a future implementation needs them and the semantics
are narrow enough to test.

Agent-session harness inputs are runner-side concerns, not public manifest
syntax in this slice. The current internal harness path may use the prepared
workspace, case metadata, model output text, output directory, repetition, and
deterministic task log paths internally, plus validated helpers to list
workspace file paths and directory paths, check workspace file existence, read
or write UTF-8 workspace text, and delete workspace files. File listings
include regular files only, use sorted POSIX workspace-relative paths, and
observe files created earlier in the same harness invocation. Symlinks to
regular files are listed only when their target resolves inside the prepared
workspace. Directory listings include nested directories, use sorted POSIX
workspace-relative paths, exclude the workspace root, files, and symlinks
including symlinks to directories, and observe directories created earlier in
the same harness invocation. File existence checks return true only for
existing regular files, including in-workspace symlinks to regular files, while
missing paths and directories return false. File deletes use the same path
boundary, return true after deleting an existing regular file or in-workspace
symlink-to-file workspace entry, return false for missing paths and directories,
and unlink symlink entries without deleting their targets. Future harnesses may
add pack metadata and model/adapter/endpoint/default context. Pack authors
should not rely on manifest-declared shell commands, task environment, pack-level
harness defaults, or workspace retention because those fields do not exist yet.
The only task timeout field is the narrow `harness.timeout_s` policy described
below.

The runner retains the prepared generation at `baseline/<case-id>/rep-NNN/`
(outside the harness workspace). Patches compare that copy to the workspace;
fixture id/path metadata remain manifest provenance. Harnesses must not mutate
the baseline. Capture uses fixed limits documented in the specification: 4 MiB
per input, 32 MiB total input, 8 MiB patch output, 10,000 tree entries, 4,000
lines per diffed input and 16,000,000 line pairs across diffs. A ceiling failure
aborts the measured row with retained paths, without accepting a partial patch.
These are runner policies, not new manifest configuration fields.

#### Public Harness Selection

Public harness selection is implemented narrowly as an explicit case-local
table on `repo-task` cases:

```toml
[[cases]]
id = "fix-repo"
kind = "repo-task"
prompt_file = "prompts/fix-repo.md"
fixture_refs = ["repo"]
harness = { id = "fenced-patch", timeout_s = 5 }
scoring = { mode = "verify-script", script = "verify/fix-repo.py" }
```

Rules:

- `harness.id` names a runner-known public harness. `fenced-patch` routes to the
  existing fenced model-output `diff`/`patch` executor. `external-agent` routes
  to the runner-owned external subprocess harness and requires
  `BENCHPACK_EXTERNAL_AGENT_ARGV` when the CLI runs the pack.
- Production external harnesses are public repo-task harnesses and must be
  selected by explicit case-local `harness.id` values. Selection must
  not be inferred from model names, adapters, endpoints, fixture shape,
  verifier choice, host environment, or pack id.
- When `harness` is absent, the default/current behavior remains the fenced
  `diff`/`patch` executor for compatibility.
- `harness` is accepted only on `repo-task` cases. The loader rejects
  non-table `harness` values, missing `id`, non-string `id`, unknown ids, and
  unexpected keys. The only supported keys are currently `id` and
  `timeout_s`.
- `harness.timeout_s` is optional. When present, it must be a finite positive TOML
  integer or float no greater than 2,147,483 seconds. NaN, infinities, oversized
  integers, booleans, strings, zero, negative values, arrays, and tables are rejected. It bounds the selected task harness/executor phase, not
  the adapter request and not the verifier subprocess.
- Task timeout is enforced by subprocess-backed task executors. For
  `fenced-patch`, it is passed to the unified diff preflight and apply calls.
  Preflight tries `git apply --check --recount` first, then standard
  `git apply --check` if recount rejects the diff. The apply call uses the mode
  that passed preflight. The recount mode accepts otherwise valid unified diffs
  whose hunk line counts are inaccurate, which is common in model output. The
  timeout is applied independently to each subprocess call rather than as one
  shared phase budget. A timeout during `git apply --check` leaves the
  workspace unchanged, writes deterministic task stderr, and still allows patch
  capture and verifier execution. A timeout during the actual `git apply` after
  successful preflight is a runner failure because the workspace may be
  partially changed. For
  `external-agent`, a subprocess timeout is captured in the task stderr log
  after the runner stops the external process group with a bounded
  terminate-then-kill cleanup policy.
  Shipped example edit writers sync staged files and distinct held parent
  directories. A post-publication directory-sync failure retains complete visible
  edits and reports uncertain durability; inspect before manually retrying.
  Compensation also syncs changed parents and reports any uncertain rollback.
  Example cleanup attempts all owned temporary unlinks and descriptor closes;
  errors keep the primary verdict, with fixed notes and a separate stderr warning.
  These are example storage guarantees, not new manifest or result fields.
- Runner-side internal in-process harness callables cannot be combined with
  task timeout.
- Public harness selection does not change adapter request or result schemas.
  The generated external-agent context file is harness input and is not
  duplicated into `run.jsonl`. The context-provided
  `task/<case-id>/rep-NNN.model-calls.jsonl` path is optional and is not
  required, pre-created, or added to `run.jsonl` by the runner. If the file
  exists, the runner validates only allowlisted safe telemetry fields for
  aggregate `summary.md` and `benchpack report` summaries. Harness-owned model
  calls remain runner/harness concerns rather than normal adapter request
  fields.
- Existing task logs remain `task/<case-id>/rep-NNN.stdout.log` and
  `task/<case-id>/rep-NNN.stderr.log`.
- Patch capture still happens after the selected task phase and reflects the
  post-task workspace. Verifier execution still happens after patch capture.
- Repo-task warmups remain rejected until a later warmup contract defines fresh
  workspace isolation and artifact behavior.
- External harnesses may mutate only the prepared workspace and write only
  allowed run-output artifacts. Pack-owned fixtures, prompts, verifier scripts,
  source docs, and raw model artifacts remain immutable or runner-owned.
- Task environment configuration, workspace retention, richer task
  status/reporting, pack-level harness defaults, full production external
  coding-agent integration, and repo-task warmups are separate future slices,
  not implicit support in `harness`.
- This narrow selection adds no CLI flags, `run.jsonl` fields, adapter schema
  changes, raw artifact path changes, or task log path changes.

The public external subprocess harness manifest shape stays as small as the
current public table:

```toml
[[cases]]
id = "fix-repo"
kind = "repo-task"
prompt_file = "prompts/fix-repo.md"
fixture_refs = ["repo"]
harness = { id = "external-agent", timeout_s = 120 }
scoring = { mode = "verify-script", script = "verify/fix-repo.py" }
```

The manifest does not name the command. The runner loads
`BENCHPACK_EXTERNAL_AGENT_ARGV` when an `external-agent` case is selected. The
value must be a JSON array of non-empty strings without NUL bytes; it is not
shell-parsed and plain command strings are rejected. The runner appends
`--workspace <prepared-workspace>`, `--case <case-id>`,
`--output-dir <run-output-dir>`, `--repetition <N>`, and
`--context <run-output-dir>/task/<case-id>/rep-NNN.context.json` before
executing the subprocess without a shell in the prepared workspace. On
`harness.timeout_s`, timed-out external subprocesses are cleaned up as a POSIX
process group with bounded termination and kill escalation before timeout task
logs are written. Missing or malformed configuration fails before run output
directory creation and before adapter calls.

This shape keeps explicit case-local selection, optional task-phase timeout, no
task command list, no task environment table, no shell expansion, no secrets
handling, no workspace retention flag, and no pack-level harness default.

External harness inputs are runner-side invocation context, not additional
manifest syntax. The public external-agent subprocess receives appended
workspace, case id, output directory, repetition, and context-file arguments.
The context JSON has `version = 1` and includes case metadata, pack metadata,
loaded prompt text, fixture refs and source repo metadata, task log paths,
selected harness options, optional run metadata path, optional model-call JSONL
path, model, adapter id, endpoint argument, request defaults, and compatibility
options as explicit harness input. Those values do not alter normal adapter
request/result schemas and do not create new `run.jsonl` fields by default.

External harnesses may mutate only the prepared workspace. They may write the
existing task stdout/stderr logs through runner-owned capture and may
optionally write JSONL model-call telemetry to the context-provided
`task/<case-id>/rep-NNN.model-calls.jsonl` path. The runner does not require,
pre-create, or add that file to `run.jsonl`. When it exists, the runner parses
only the recommended safe telemetry shape for summaries; invalid or unsafe
lines are counted but not echoed. The recommended minimal line is:

```json
{"schema_version":1,"sequence":1,"model":"test-model","ok":true}
```

Each line should describe one harness-owned model call. `schema_version` is
currently integer `1` for this recommended shape, `sequence` is the positive
call sequence within the external-agent task phase, `model` is the model id
when known, and `ok` records whether the call completed successfully. Optional
fields may include `started_at`, `ended_at`, `duration_s`, `adapter`,
`endpoint`, `response_format`, `token_budget_field`, `finish_reason`,
`prompt_tokens`, `output_tokens`, `cached_prompt_tokens`, and a short `error`
string for failed calls. The summary allowlist is exactly those fields.
Summary output reports aggregate counts, success/failure/error counts, unique
model/adapter/endpoint/request-shape/finish labels, summed duration, and summed
token fields;
safe string fields must be short and must not contain control characters or
Unicode separator characters other than plain spaces. `endpoint` is treated as
a label rather than a URL. Values containing URL schemes, query strings, or
userinfo markers are invalid for summaries. Summary output does not report
full prompts, full responses, request bodies, headers, environment variables,
API keys, bearer tokens, credentials, or short error text. Other additional
explicit harness artifacts under the run output directory require a later
schema slice. They must not write pack-owned fixtures, prompts, verifier
scripts, source docs, normal adapter `raw/` artifacts, `hardware.json`,
`run-metadata.json`, or paths outside the prepared workspace and allowed
run-output artifacts. Patch capture still compares the source fixture to the
post-task workspace, and verifier execution still follows patch capture.

The source-controlled `examples/external-agent/reference-agent.py` script is a
deterministic local reference for this handoff. It reads the appended context,
checks the core public fields, writes a small workspace marker file, and writes
one recommended model-call JSONL line. It is not a manifest command, does not
make live model calls, and does not make the optional model-call log a runner
schema.

The sibling `examples/external-agent/model-call-agent.py` script demonstrates a
deterministic harness-owned call boundary without changing the manifest format.
It accepts an example-owned `--model-call-url` that must point to an HTTP
loopback host without credentials or query string, sends one tiny local HTTP
JSON request containing only safe identifiers such as case id, repetition, and
model, writes the deterministic response content inside the prepared workspace,
and writes one safe JSONL telemetry line to the context-provided model-call
path. It remains example guidance; the runner summarizes only allowlisted safe
fields from the optional JSONL file and keeps the full payload outside
`run.jsonl`.

Directory fixture semantics for repo-task cases:

- The referenced `kind = "repo"` fixture is immutable source. The runner must
  never mutate files under `benchpacks/<pack>/fixtures/`.
- The runner prepares a fresh copy under the run output directory for every
  measured execution at `workspace/<case-id>/rep-NNN/`. The runner includes
  `rep-001` even when `defaults.repetitions = 1`. If the destination already
  exists, the run fails rather than merging into it. Repo-task warmups are
  rejected for now; if they are later supported, each warmup also gets a fresh
  copy and does not share mutations with measured repetitions.
- Repo fixtures must not contain symlinks that would escape workspace
  isolation. Absolute symlinks and relative symlinks whose target resolves
  outside the source repo fixture are rejected before copying. Internal
  relative symlinks may be preserved.
- Future mutation is allowed only inside the disposable workspace. Pack
  fixtures, prompts, verify scripts, and other source artifacts remain
  read-only by contract.
- The internal agent-session harness path follows the same write boundary: it
  may inspect and mutate the prepared workspace through validated runner-owned
  helpers and write the existing task logs under the run output directory, but
  must not mutate pack-owned fixtures, prompts, verifier scripts, source docs,
  or public adapter/result schemas by default.
- The current CLI mutation source is narrow and model-output-only: after the
  adapter call, the runner invokes the default internal task executor. It
  extracts the first fenced code block whose info string is exactly `diff` or
  `patch`, treats the block body as a unified diff or an explicit full-file
  replacement whose first content line is
  `*** Begin File: <repo-relative-path>` and whose final marker line is
  `*** End File`, and applies it from the prepared workspace root. Replacement
  blocks write UTF-8 text with LF-canonicalized line endings; trailing
  whitespace on the end marker is tolerated.
  Non-matching fenced blocks are ignored. If no matching block exists, if the
  block is empty, if paths are unsafe, if the replacement marker/content is
  invalid, or if the diff cannot be applied cleanly, the workspace remains
  unchanged, task stderr records a deterministic message, and the measured row
  is still written.
- Repo-task execution must not write outside the run output directory and the
  prepared workspace, and pack contracts must not depend on implicit network
  access or private local host paths.
- Multiple repo fixtures are not allowed until merge/copy rules are explicitly
  documented. Non-repo directory fixtures in repo-task `fixture_refs` are
  reserved and are rejected by the current repo-task runner.
- Referenced file fixtures keep the existing prompt-assembly behavior. They are
  not copied into the workspace or exposed to verifiers unless a later explicit
  field says so.
- Directory fixtures outside repo-task execution remain metadata-only.

Workspace and artifact layout:

- Workspaces live under the run output directory, for example
  `workspace/<case-id>/rep-NNN/`.
- Measured repo-task `run.jsonl` records include a top-level `workspace` object
  with `path`, `source_fixture_id`, and `source_path`. The path is relative to
  the run output directory. The source path is the manifest-declared fixture
  path, not an absolute resolved path.
- Patch capture writes a deterministic diff artifact at
  `patch/<case-id>/rep-NNN.diff`, including `rep-001` for single-repetition
  packs. Measured repo-task records include a top-level `patch` object with the
  run-relative `path`. Empty changes still create an empty patch file and
  record `patch.path`.
- Task log capture writes deterministic stdout/stderr artifacts at
  `task/<case-id>/rep-NNN.stdout.log` and
  `task/<case-id>/rep-NNN.stderr.log`, including `rep-001` for
  single-repetition packs. Measured repo-task records include a top-level
  `task` object with run-relative `stdout_path` and `stderr_path`. For current
  CLI runs, these files record the default fenced unified-diff or explicit
  replacement-file extraction/application phase. On successful application
  stdout contains a short deterministic success message and stderr is empty;
  no-patch and rejected-patch outcomes are recorded in stderr. For internal
  harness runs, the same files record the harness task phase without adding
  result fields.
- External-agent context capture writes deterministic runner-owned context JSON
  at `task/<case-id>/rep-NNN.context.json` for public `external-agent`
  executions only. The file is harness input and is not referenced from
  measured `run.jsonl` rows.
- External-agent model-call logs, when a public external harness chooses to
  write them, use the context-provided
  `task/<case-id>/rep-NNN.model-calls.jsonl` path. The runner does not create
  or require the file, and measured `run.jsonl` rows do not reference it. Safe
  allowlisted telemetry is summarized in `summary.md` and `benchpack report`
  when the file exists. Harness authors should prefer the recommended per-call
  JSON object shape shown above, starting with
  `{"schema_version":1,"sequence":1,"model":"test-model","ok":true}`.
- Verifier execution for `scoring.mode = "verify-script"` writes artifacts at
  `verify/<case-id>/rep-NNN.json`,
  `verify/<case-id>/rep-NNN.stdout.log`, and
  `verify/<case-id>/rep-NNN.stderr.log`, including `rep-001` for
  single-repetition packs. Measured repo-task records include a top-level
  `verify` object with run-relative `path`, `stdout_path`, and `stderr_path`.
  They also include `repo_task.status` (`"passed"` for exit code `0`,
  `"failed"` for nonzero or verifier timeout) and
  `repo_task.verify_exit_code` (the integer process exit code, or `null` on
  timeout). Timeout rows keep the same artifact and result object shape and set
  top-level scoring to `{"mode": "verify-script", "passed": false}`.
- Model request/response payloads remain under `raw/`; repo-task workspace,
  patch, task logs, external-agent context/model-call artifacts, and verifier
  artifacts are conceptually separate.

The current directory snapshot diff is deterministic and does not require the
fixture or workspace to be a Git repository. It compares the immutable source
fixture directory to the prepared workspace after the adapter call, orders paths
lexicographically by POSIX-style relative path, emits unified diffs for UTF-8
text file additions, deletions, and changes, emits deterministic marker lines
for binary additions, deletions, and changes, and ignores empty directories.
UTF-8 text diffs preserve line endings and final-newline state, with Git mode
headers for executable files. Symlink diffs preserve literal link targets and
mode 120000 for additions, deletions, retargeting, and regular-file transitions;
mixed symlink and regular-file patches replay through the fenced-patch executor.

Cleanup should be deterministic. Keeping a workspace after a run should be an
explicit runner option or future manifest-independent debug setting, not
implicit behavior. Curated commits should normally include small summaries,
`hardware.json`, compact `run.jsonl`, and small explanatory artifacts such as
patch diffs or `verify.json` when useful; full workspaces and large logs should
usually remain local or ignored.

## Scoring

A pack can declare default scoring at the top level. Cases override it inline
when they need a different mode.

Scoring schema files must be UTF-8 JSON objects. Invalid UTF-8 and JSON nesting
that exceeds the decoder limit raise `InvalidScoringSchemaError` during loading,
with a short category message that does not include document contents.

### Pack-level default

```toml
[scoring]
mode = "contains"
expected = "Paris"
```

### Per-case override

```toml
[[cases]]
id = "json-output"
kind = "chat"
prompt = "Return a JSON object with key 'city'."
scoring = { mode = "json-schema", schema = "fixtures/city.schema.json" }
```

### Modes

`none`
: No scoring. The run is recorded but no pass/fail is computed.

`contains`
: Output must contain the `expected` string. Manifest loading requires a
  string `expected`; an empty string is valid.

`equals`
: Reserved; not implemented by the scorer yet. Intended behavior is that output
  must equal `expected` exactly after trimming whitespace.

`regex`
: Output must match the regular expression in `pattern`. The scorer uses
  Python's standard `re.search(pattern, output)` with no implicit flags. Pack
  authors who need multiline, dotall, or other flag behavior should use inline
  regex flags or explicit character classes in the pattern. Manifest loading raises `PackError` for missing or nonstring `pattern`
  and invalid regular expressions before any model execution. Empty patterns
  are valid.

`json-schema`
: Output must parse as JSON and validate against the pack-relative JSON schema
  file declared in `schema`. The runner resolves `schema` inside the pack
  directory at manifest-load time, reads it as a JSON object, and rejects
  absolute paths, `..` escapes, missing files, invalid JSON, and non-object
  schemas. The executable scorer implements the compact deterministic subset
  used by bundled packs: `type`, `required`, `properties`,
  `additionalProperties = false`, `items`, `enum`, `const`, string length
  bounds, and numeric bounds. The `integer` type accepts finite mathematically
  integral numbers such as `1.0` and `1e0`, excluding booleans and fractions.
  Output decoding rejects duplicate object members at every depth, even when
  their values agree. Diagnostics use bounded previews and an explicit
  `[truncated]` marker, with at most 1024 UTF-8 bytes per error.
  Schema and output decoding reject NaN, Infinity and -Infinity, including
  nested values. Decimal and exponent literals must fit the decimal
  representation and pass the finite float overflow check. Integer literals
  remain subject to Python's integer string digit limit (4300 digits by default).
  Numeric equality, bounds, and integer checks use the exact values from
  both JSON documents, including equivalent decimal spellings. Diagnostics
  print schema numbers as JSON number literals, such as `1.5`.
  `const` and `enum` use JSON-value equality:
  booleans are distinct from numbers, so `true` does not match `1` and `false`
  does not match `0`. Unknown schema keywords are ignored. Invalid JSON model
  output or schema-shape mismatches produce a normal scoring failure, not a
  runner crash. Failed `json-schema` scoring envelopes may include an `error`
  string describing the invalid JSON or first schema mismatch. This scoring
  mode checks raw adapter output text only; it does not request native tool
  calls from an endpoint.

`verify-script`
: Implemented for measured `repo-task` executions only. The runner resolves
  `script` as a pack-relative path, rejects absolute paths and paths that
  resolve outside the pack root, and requires an existing file. It runs the
  script with the current Python interpreter as `sys.executable <script>` after
  workspace preparation, adapter execution, and patch capture, but before
  writing the measured row.

  `timeout_s` may be declared in the same effective scoring table as
  `mode = "verify-script"` and `script`. It must be a finite positive TOML integer or
  float; NaN, infinities, values above 2,147,483 seconds, booleans, strings, zero,
  and negative values are rejected at manifest load time. When `timeout_s` is absent, the verifier timeout defaults to
  `300.0` seconds. This is manifest-only verifier timeout configuration:
  `harness.timeout_s` is the separate repo-task task-phase timeout. There is no
  CLI timeout flag and no broader timeout policy.

  `environment` may be declared in the same effective scoring table as
  `mode = "verify-script"` and `script`. It must be a TOML table whose keys and
  values are strings. Keys must match `^[A-Za-z_][A-Za-z0-9_]*$`; empty names,
  names containing `-`, `=`, whitespace or control characters (including trailing
  line breaks), and names starting with a digit
  are rejected. Values must be strings; empty string values are allowed, while
  values containing NUL, booleans, numbers, arrays, and nested tables are
  rejected at manifest load time. When `environment` is absent, verifier
  subprocesses inherit the current runner environment exactly as before. When
  present, the runner copies the current environment, overlays the manifest
  entries, and passes that copy only to the verifier subprocess. There is no CLI
  environment flag, no task environment configuration, no shell expansion, no
  variable interpolation, no templating, no path resolution, no secrets
  handling, and no result fields for environment values.

  The verifier receives deterministic arguments:
  `--workspace <absolute prepared workspace path>`, `--case <case id>`,
  `--pack-id <pack id>`, `--pack-version <pack version>`,
  `--source-fixture-id <repo fixture id>`,
  `--patch <absolute patch artifact path>`, and
  `--output <absolute verify JSON path>`.

  Exit code `0` means pass; any nonzero exit code means fail. Verifier
  subprocesses are bounded by the effective scoring timeout. A timeout is
  recorded as a completed failed measured row with
  `repo_task.verify_exit_code = null` and top-level scoring
  `{"mode": "verify-script", "passed": false}`.

  The runner captures stdout/stderr to deterministic log artifacts and ensures
  the structured JSON exists. If the script does not create the requested JSON,
  the runner writes `{"exit_code": <int>, "passed": <bool>}`. If the script
  writes a JSON object, the runner preserves it while forcing `exit_code` and
  `passed` to match the process result. On timeout, stdout/stderr logs are
  still created, captured partial output is written when Python exposes it, and
  the structured JSON is created or corrected with authoritative
  `exit_code: null`, `passed: false`, `timed_out: true`, and `timeout_s`.
  If timeout-time JSON is missing, malformed, or not an object, the runner
  replaces it with that minimal authoritative timeout object. Non-repo-task
  cases that request `verify-script` fail clearly. The verifier must not mutate
  pack-owned source fixtures.

`llm-judge`
: Reserved; not implemented by the scorer yet. Intended behavior is to send the
  output to a configured judge endpoint. Per D-004 this mode must be declared
  explicitly in the pack; it is never a default and never inferred.

### Relationship to `verify/`

Scripts under `verify/` are used by scoring entries that reference them via
`mode = "verify-script"` and a `script = "verify/..."` path. Implemented inline
declarative modes (`contains`, `regex`, and `json-schema`) do not need
`verify/` and should be preferred for fast deterministic prompt-output checks.
`verify-script` is the deterministic scoring mode for measured repo-task
correctness.

## Requires (TBD)

`docs/specification.md` lists per-pack runtime requirements (model family,
minimum context, streaming support) as part of `benchpack.toml`. The exact
`[requires]` shape is not locked yet. Until it is, packs should describe
requirements in prose in the pack's `README.md`, and the runner should fail
loudly when a hard requirement is unmet.

## Result Compatibility

Result records must include the pack id and version. Comparisons should warn when
pack versions differ.

### Finite timeout budgets

Both `scoring.timeout_s` and `harness.timeout_s` must be numeric TOML values
that convert to a float in the range `0 < timeout_s <= 2147483`. This upper
bound fits portable signed 32-bit millisecond subprocess waits. NaN, infinities,
overflowing integers, values above the bound, zero, negative values and booleans are rejected at pack loading. Integer and
fractional budgets are supported; absent-field defaults are unchanged.

### Model-call sidecar ingestion limits

Optional `task/<case-id>/rep-NNN.model-calls.jsonl` logs are read incrementally:
16 MiB per file, 64 KiB per physical line including line endings, and 10,000
nonblank rows per file. Limits apply to actual bytes, including blank lines.
An exceeded budget fails reporting with `ModelCallLogError`. Invalid JSON,
decoder-limit failures and durations that cannot convert to finite nonnegative
floats count as invalid telemetry rows without retaining the row text. Invalid
UTF-8 and I/O failures are controlled file errors. Safe-field rejection remains
unchanged; split historical logs exceeding these limits before reporting.

### Fixed verifier and repo-fixture ceilings

Verifier supplemental JSON is limited to 1 MiB from a no-follow regular file;
refusal is supplemental and does not override exit status. Verifier logs have
8 MiB per-stream and 12 MiB combined disk ceilings. Overflow terminates the
owned process group and fails verification with `output_limit: true`.
Repo-fixture preparation permits 20,000 entries and 512 MiB total copied bytes
across workspace plus baseline, checked before output allocation and during
copying. Directory/root/link entries count; symlinks remain links. Large packs
should reduce their fixtures rather than rely on unbounded staging.

### Pack text and schema admission

`benchpack.toml` and each scoring schema have a 1 MiB file ceiling. Prompt files
and referenced text fixtures have a 4 MiB ceiling each. All must be regular
files; reads remain bounded if files grow. Loading has a shared 16 MiB allowance
for manifest bytes, schema/prompt/fixture reads per use, inline prompt copies
and fixture delimiters. Repeated references consume the allowance again.
Directory fixtures are not text inputs; repo copies use the separate shared
fixture ceilings above. Refusal raises a controlled pack error before execution.
JSON schemas must use unique member names in every object, including nested
`properties` and definitions. Duplicate `type`, `required` or any other member
is an error in either order; split/repair invalid packs before running them.

### Result and metadata interpretation

Pack manifests are unchanged. Runtime metadata extensions must contain finite,
unambiguous JSON; duplicate members and nonfinite numbers are rejected before a
run. The Python metadata writer requires string keys in nested objects as well
as at the root. Every object in imported `run.jsonl` also requires unique member
names.
Result artifacts are runner-owned: an external harness must not replace
`run.jsonl`, `summary.md`, `hardware.json`, `run-metadata.json` or their output
directory with links or another directory generation. These parent write checks
do not sandbox a same-user harness. See the specification for failure/recovery
and opened-descriptor admission rules.

Product-offer matching reports sampled owned-process-group RSS with explicit
`memory_scope`, `memory_samples` and `memory_complete` evidence. Incomplete
memory evidence makes the combined score unavailable; see the pack README.

Product-offer candidate CSV/metrics admission has shared byte/row limits and
strict finite unique-member metrics JSON; see the pack README for ceilings.

Product-offer AP uses whole tied-score threshold groups: recall increment times
precision at each group end, summed without interpolation (zero with no positives).
The best-hidden row maximizes the exact F1 ratio, choosing the highest score
threshold on exact ties. Each row's F1 is that ratio rounded half-even from its exact value to six decimal places;
thresholds keep full, round-trip precision in the JSON and curve CSV.
Passing requires exact B-cubed F1 of at least `0.70` and exact pairwise cluster
F1 of at least `0.20`. Both reported cluster F1 values round to six decimal places.

Product-offer invalid evidence has no numeric quality/combined score. Its PR
reference `pr_curve.path` points to an immutable generation-specific CSV.
Resolve relative references from the result JSON directory and use legacy
absolute references as stored.
The scorer syncs the curve before committing the JSON reference. A failure
to sync the output directory after result replacement reports uncertain
durability for the visible result.

Billiger fixture publication stages/validates five CSVs plus the report and
serializes writers, with rollback and retained recovery data on compensation failure.
