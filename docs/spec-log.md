# Spec Log

Use this file for dated changes to the benchmark design. It is intentionally
lighter than ADRs: decisions go in `docs/decisions.md`; this file captures the
working history and open questions.

## 2026-11-30 (round 242 B20)

- Require the acknowledged result stream for later appends and summary
  publication.
- Sync the restored stream length after a failed append. Retire the reporter
  if rollback durability is uncertain and preserve the original append error.

## 2026-11-30 (round 239 B27)

- Store the product-offer curve reference relative to its result JSON.
  Continue to accept legacy absolute references.
- Sync staged score artifacts and the installed curve before committing the
  result. Report a final directory sync failure as uncertain durability.

## 2026-11-30 (round 239 B26)

- Require binary hidden eval-pair labels before product-offer candidate execution.
- Require two distinct test offers per eval pair, with either endpoint order
  allowed under distinct pair IDs.

## 2026-11-27 (round 232 B19)

- Select the best product-offer pair threshold using the exact F1 ratio,
  keeping the highest threshold on ties.
- Evaluate the inclusive B-cubed and pairwise cluster pass minima using exact
  F1 before rounding the published metrics.
- Publish every curve row's F1 from the same exact ratio and keep thresholds at
  full, round-trip precision in `best_hidden` and the curve CSV. Published
  count ratios round half-even from their exact values.

## 2026-11-27 (round 232 B18)

- Validate product-offer fixture identities, hidden-label coverage and eval
  pair endpoints before candidate execution.
- Retain installed product-offer curves when JSON replacement raises, including
  when the new reference has already become visible.

## 2026-11-24 (round 186 B20)

- Gate case-level prefill parity on matching pack versions in compare and
  report tables.
- Reject nonfinite JSON numbers at any depth while reading `run.jsonl` and
  report the file and physical line.

## 2026-11-24 (round 183 B15)

- Bound harness workspace inventories to 64 directory levels below the root.
- Check that harness text reads retain the same file generation at the opened
  descriptor and resolved directory entry.

## 2026-11-21 (round 180 B38)

- Limit report and comparison run references before opening files.
- Check report-set manifest stability on the opened descriptor and allow
  atomic replacement of its pathname.

## 2026-11-21 (round 180 B19)

- Render run summary hardware and metadata as literal text and retain note
  paragraph breaks.
- Bound expanded run metadata by value occurrences and depth before serialization.

## 2026-11-21 (round 177 B14)

- Retire each owned descriptor once when a directory close fails during
  contained result traversal and preserve the original failure.
- Require complete writes and successful close for contained copies. Remove the
  owned destination on error and attach a note if cleanup also fails.

## 2026-11-21 (round 175 B28)

- Compare JSON-schema numbers exactly and apply the same numeric admission to
  pack schemas and model output; diagnostics keep JSON number spellings.
- Reject nonstring dictionary keys before serializing metadata from Python.

## 2026-11-21 (round 174 B26)

- Reserve all path-derived labels before assigning compare/report run suffixes.
- Reject records with missing, nontext or blank case IDs before aggregation.

## 2026-11-21 (round 173 B25)

- Count each malformed non-null timing or token section once in the shared
  compare/report metric warning. Keep missing and null sections compatible.
- Refuse a compare/report input set when a later reference to the same opened
  inode disagrees with the first read's size or nanosecond mtime/ctime.

## 2026-11-21 (round 171 B23)

- Use the bounded context read diagnostic for example context open failures.
- Close each opened context descriptor once and preserve the admission failure
  if closing also fails. A close-only failure uses the bounded read diagnostic.

## 2026-11-21 (round 168 B26)

- Validate supplied pack identities before compare/report group cases. Keep
  rows with absent pack IDs readable as unlabeled legacy data.
- Exclude cached prompt counts above the row's prompt count from cache
  coverage, leaving prefill parity incomplete.

## 2026-11-21 (round 167 B18)

- Isolate hardware probe close errors so cleanup reaches the remaining handles
  and child wait while preserving the probe result.
- Bound Linux release metadata to 64 KiB from a stable regular-file target
  and keep CPU, memory and GPU metadata when distribution evidence is unavailable.

## 2026-11-20 (round 163 B28)

- Require a complete read of the opened result stream before admitting its
  records and digest.
- Reject incomplete and changing agent-wrap datasets before decoding. Allow
  atomic replacement when the opened generation is complete and stable.

## 2026-11-20 (round 163 B27)

- Read duplicate registry groups and members in one ordered SQLite projection.
- Sync the staged static site and its files before promotion. Retain the prior
  generation and report uncertain durability when the parent sync fails.

## 2026-11-20 (round 161 B24)

- Acknowledge JSONL appends after file sync and sync the directory before
  the first receipt for each file. Retire the reporter on uncertain durability.
- Bind report hardware and runtime sidecar reads to the admitted result
  directory identity, including when the input is a directory alias.

## 2026-11-20 (round 157 B26: standalone run metadata publication)

- Require an absent or regular `run-metadata.json` destination before staging
  and copying permissions. Refuse symlinks and other special destinations.
- Preserve the publication exception and attach a note when stage cleanup
  also fails. Propagate a cleanup-only exception directly.

## 2026-11-20 (round 155 B30: comparison admission)

- Translate collection input open failures into the same controlled errors as
  read failures in compare and report. Release any descriptor the reader acquired.
- Cap shared comparison summaries at 100,000 run/case pairs before constructing
  summaries. Include missing-case placeholders in the count.

## 2026-11-19 (round 152 B26: measured output integrity)

- Retire the reporter if an output descriptor fails to close after a complete
  JSONL append. Keep the disk evidence for inspection and block summaries and
  retries through that reporter.
- Reject nonfinite hardware telemetry before sidecar publication and report the
  encoding error via the CLI right after hardware collection, before output
  creation or model calls. Preserve previous hardware bytes and measured rows.

## 2026-11-17 (round 135 B08: independent HTTP retirement)

- Retain detached sockets and attempt timer cancel/join, socket shutdown,
  response/connection/socket close independently. Timer joining has a 100 ms cap.
- Preserve the initiating failure/interrupt; add fixed private notes and a stderr
  warning for uncertainty. Cleanup-only failure cannot return response bytes.
- Fault regressions failed before the fix. Cover every owner after success,
  parse failure, timeout and interrupt, plus cleanup cancellation, live timers,
  failed stream close with a real socket, and interrupted resolver admission.

## 2026-11-17 (round 135 B08: complete example HTTP lifetime)

- Bound system DNS with four admitted daemon jobs; timed-out libc work retains
  capacity until completion, without a queue or exit-time join.
- Carry one monotonic deadline through TCP attempts, TLS and request/response I/O.
- Offline regressions fail on the prior transport: stalled/repeated resolution,
  late resolution without request delivery, multiple addresses and silent TLS.

## 2026-11-17 (round 128 B13: streamed answer identity)

- Bind the single requested OpenAI answer to exact integer index 0. Maintain
  local-server compatibility by interpreting a missing singleton index as 0.
- Reject multiple choices, duplicate indices and explicit malformed/nonzero
  indices before retaining event text/usage. Keep usage-only events and `[DONE]`.
- Offline regressions cover interleaving, reordered arrays, duplicate choices,
  bool/null/string/float indices, late refusal without metric credit, stream
  closure/recovery and correct index-0/missing-index text, usage and TTFT.

## 2026-11-17 (round 128 B13: unambiguous core responses)

- Reject duplicate decoded object members, including escaped aliases, recursively
  at core OpenAI/Ollama response boundaries and OpenAI SSE event admission.
- Keep a 2000-character raw text preview instead of normalized conflicting JSON;
  clear scoring output and token/rate/TTFT credit after invalid SSE events.
- Synthetic MockTransport regressions cover both member orders, nested usage,
  content and extension objects, HTTP failure evidence and subsequent recovery.

## 2026-11-17 (example cleanup verdict preservation)

- Make owned temporary unlink and descriptor/stream close cleanup best-effort;
  preserve primary errors, causes and interruption identity with fixed notes.
- Report cleanup-only residue on stderr while keeping the applied-edit verdict;
  continue all cleanup and keep explicitly retained rollback backups.
- Offline faults combine publication, rollback, unlink and close failures,
  interrupts, uncertain durability and staging stream-close failure.
- Bind the cleanup verdict to the helper's own unwinding exception, not a
  caller's handled exception; a held-directory identity failure during
  acknowledgement still reports uncertain durability.
- Write the fixed cleanup warning to stderr on failure paths too, since example
  agents print only the primary message; cover it through an example edit entry.
- Keep interrupt/exit identity during the post-publication acknowledgement and
  note the visible, uncertain publication on it; an interrupt during the
  compensation sync carries the full rollback outcome.

## 2026-11-17 (example edit directory durability)

- Acknowledge staged example replacements across all distinct held parent
  directories, including marker/log roots; sync compensating namespace changes.
- Keep complete visible edits after a publication directory-sync failure and
  report uncertain durability separately from a pre-publication refusal.
- Offline fault fixtures cover two-root acknowledgement and rollback sync,
  including restoration and removal of newly created targets.

## 2026-11-16 (reference agent storage boundary)

- Reuse bounded opened regular context snapshots and duplicate-member admission;
  require exact integer version/repetition before any artifact write.
- Reuse staged descriptor-relative replacements across marker and telemetry roots,
  refusing links/exchanges and restoring owned originals after reported failure.
- New reference artifacts use 0600; existing modes survive. Failed rollback retains
  original backups and is explicit; concurrent writers must still be serialized.

## 2026-11-16 (publication lock ownership)

- Bind bundle/site lock admission to a single-link regular opened inode and its
  current stable name after flock; refuse unsafe locks before staging.
- Preserve body failures and interrupts during unlock/close, attaching fixed
  secondary failure categories; attempt both release stages on every exit.

## 2026-11-14: round 94 result contracts

- Validated the entire runtime metadata JSON domain before execution.
- Bound reporter writes to the original output-directory identity and regular
  descriptors, with local malicious harness regressions.
- Preserved prior summaries on publication failures and primary append errors
  when descriptor rollback fails; uncertain streams refuse further writes.
- Refused recursive duplicate result members and FIFO/link replacement on open.
- Fixed overflow in finite even-length medians and rejected mixed prompt/cache
  repetition regimes across directory and registry reports.

## Format

```text
## YYYY-MM-DD

### Changed
- ...

### Open Questions
- ...
```

## 2026-11-14 (round 95 scoring, probes and comparison)

### Changed
- B11: reject duplicate model-output JSON members; bound and escape schema
  diagnostics to 1024 UTF-8 bytes with explicit truncation.
- B12: bound probe output to 64 KiB and share one collector deadline; retire
  owned process groups and reap leaders, including on selector setup failure.
- B13: refuse mixed runtime/pack-version identities; use completed rows for
  medians and cache parity, with explicit failure counts and `no-success`.
  Registry report/site exports also refuse mixed runs; import keeps row identity.
- B14: enforce nonnegative metric domains and exact token counts; share
  cumulative descriptor-based input admission between compare and report.

## 2026-11-14 (round 90 verifier and pack boundaries)

### Changed
- Enforce verifier log disk ceilings and total fixture copy work ceilings,
  preserving bounded logs and reported partial paths on refusal.
- Bound per-role pack text reads and cumulative assembly work before execution;
  reject duplicate JSON schema members at every object level.
- Bound optional verifier JSON reads and normalize supplemental refusal without
  changing the exit-code verdict; publish authoritative JSON atomically.

## 2026-11-13 (agent dataset and registry boundaries)

### Changed
- Bound agent datasets to 16 MiB and 10,000 rows through one regular-file
  descriptor; refuse leaf symlinks, special files, growth past the byte cap,
  invalid UTF-8 and ambiguous duplicate JSON members before registry mutation.
- Add synthetic byte/row boundary, FIFO, replacement, growth and duplicate-key
  regressions, retaining valid arrays and ordinary curated fixtures.
- Admit only finite nonnegative float-representable wall time and nonnegative
  signed 64-bit diff/node-test counters before opening a mutating connection.
- Verify the existing prune/upsert transaction with real SQLite late-insert
  errors and KeyboardInterrupt after pruning and an earlier update; independent
  reopen preserves the complete old state, and repeated retry converges.
- Close all owned registry connections explicitly after transaction exit and
  retain caller-owned helper connections. Cover repeated reads/imports with
  GC disabled plus ordinary and BaseException failure paths.
- Batch report/query/site selection under the connection's actual SQLite
  variable budget, retaining deduplication, global ordering and final limits;
  explicitly begin read transactions so a concurrent WAL writer cannot mix
  generations between batches or site tables. Verify low-limit exports against
  unrestricted results and refuse missing selectors before publication.
- Prune stale agent-wrap rows in variable-budget batches instead of one
  `NOT IN` list over every incoming label; report a missing dataset path as
  missing and name the path in symlink/special-file refusals.

## 2026-11-12 (export evidence and publication boundaries)

### Changed
- Derive repo-task patch byte counts and touched paths from one bounded,
  no-follow descriptor snapshot; FIFOs, symlinks, oversized and non-UTF-8
  patches classify as unknown mutation instead of mixing generations or
  reading without a cap.
- Read report-set manifests under a 1 MiB cap from a regular file and turn
  invalid UTF-8 and excessive TOML nesting into report errors.
- Serialize `registry site` and `registry bundle create` publishers of the same
  output with a nonblocking `flock` publication lock; a concurrent publisher
  fails without touching the output, abandoned backups are left for recovery.
- Copy bundle source artifacts through a no-follow component walk and a
  verified regular descriptor so a source or ancestor swapped to a symlink
  cannot publish outside-root bytes.

## 2026-11-12 (compare case identity and untrusted labels)

### Changed
- Group compare/report summaries in one pass per run instead of rescanning
  every record per case.
- Scope case identity to (pack id, case id) so equal case ids from different
  packs no longer merge; mixed-pack output labels cases as `<pack>/<case>`.
  Prefill parity statuses are keyed by that identity.
- Escape run labels, case ids and record-derived cells in compare, report and
  run summaries so untrusted text cannot split tables, open code spans or links,
  or emit raw HTML. Add synthetic grouping, identity and hostile-label tests.

## 2026-11-08 (registry growth and dataset ownership)

### Changed
- Persist the identity normalization revision so current imports avoid historical
  rewrites while changed revisions still backfill atomically.
- Require stable agent-wrap source identities; reject cross-source label takeover
  before schema setup and keep intentional same-source replacement.
- Bound bundle ingestion across runs, records and streamed JSONL bytes, including
  multi-bundle imports; size-check every listed artifact before hashing or
  secret scanning. Add synthetic failing-before boundary regressions.

## 2026-11-07 (bounded patch capture and prepared provenance)

### Changed
- Bound patch input/output bytes, entries, text lines and capture-wide line-pair
  work; stream bounded reads and diff emission before accepting patch evidence.
- Retain a run-owned baseline copied from the published workspace before model
  execution. Capture never rereads live fixture bytes or modes; manifest source
  metadata retain their provenance meaning. Report retained paths on failure.
- Add synthetic failing-before ceiling, growing-file, source-generation and
  baseline-failure regressions plus exact-limit and existing patch replay checks.
  Size defaults admit the largest shipped fixture and ordinary module edits; a
  synthetic dataset/module of comparable scale guards that compatibility.
  No manifest or version changes, live model campaigns or workflow changes.

## 2026-11-07 (authenticated transport and safe compact errors)

### Changed
- Reject malformed/userinfo endpoints and authenticated remote HTTP before run
  output replacement or adapter raw I/O; retain explicit loopback development.
- Persist only bounded error categories/statuses and query-free OpenAI result
  endpoints. Document raw backend evidence as private and potentially sensitive.
- Add synthetic transport admission and CLI failure/privacy regressions for both
  adapter modes, with failing-before evidence. No live model campaigns.

## 2026-11-07 (benchmark preflight and bounded result input)

### Changed
- Admit nonblank workload string versions and the documented four case kinds;
  retain custom version labels and completion/replay compatibility. Correct
  unrelated scoring fixtures that used the undocumented `prompt` case kind.
- Normalize manifest I/O, encoding and syntax plus prompt-file read failures
  into pack errors; convert the run CLI's pack boundary to controlled preflight
  exits. Update existing CLI assertions to the deliberate public error contract.
- Bound run JSONL ingestion by actual line/run bytes and retained record count;
  normalize read/decode failures before registry database mutation. Add synthetic
  failing regressions, boundary-valid imports and bounded streaming probes.

## 2026-11-07 (imported result contracts)

### Changed
- Validate finite metric conversion and signed-64-bit registry storage domains
  before database mutation; keep nonnegative tokens, positive repetitions and
  signed verifier exits. Normalize corrupt hardware JSON/UTF-8 diagnostics.
- Stream optional model-call logs under explicit file/line/row budgets and count
  overflowing durations and decoder failures as invalid safe telemetry rows.
- Add synthetic import atomicity, integer-boundary, decoder and streaming-budget
  regressions. No schema/version change or live benchmark work.

## 2026-11-06 (HTTP dependency maintenance)

### Changed
- Refresh only AnyIO to 4.14.2 and idna to 3.15 in the frozen HTTP transport
  graph for the reported 2026 advisories; retain adapter and result contracts.
- Gate CI on a pinned audit of the same frozen Python 3.14 runtime/dev graph.
  Document local audit scope and failure propagation; preserve the expensive
  reference-test deselection and cover export/audit failures synthetically.

## 2026-11-06 (copied bundle evidence and file-backed verifier output)

### Changed
- Scan and hash included files after copying into private staging; manifest row
  counts, run digests and artifact references describe the copied snapshot even
  if sources change. Recheck the telemetry allowlist on staged model-call logs.
- Write verifier streams directly to owned logs, retaining only 64 KiB diagnostic
  tails in memory. Preserve full output on success, nonzero exit and timeout,
  authoritative JSON and bounded POSIX process-group cleanup. No disk quota.
- Added source-mutation regressions and synthetic noisy verifiers; kept
  descendant, interruption, environment and CLI timeout coverage.

## 2026-11-06 (trustworthy result bundle publication and manifests)

### Changed
- Build and validate bundles in owned sibling staging directories. Forced exports
  preserve the previous complete bundle on copy, scan, manifest or publication
  failure, with backup recovery diagnostics if rollback fails.
- Bind files and required roles to unique run directories; reject duplicate paths
  and mismatched per-run row counts or run digests before SQLite import.
- Added synthetic filesystem failure and two-run manifest tampering regressions.

## 2026-10-14 (bundle secret scan for prefixed keys)

### Changed
- The bundle secret scan now matches secret-looking JSON keys and upper-case
  `KEY=value` assignments by case-insensitive substring, so `OPENAI_API_KEY`,
  `HF_TOKEN`, `client_secret` and `access_token` in run metadata no longer reach
  public bundles. Token-count keys and prose or placeholder values stay allowed.
- Added positive/negative regressions and a scan of the tracked packs and
  results.

## 2026-10-13 (workspace copy failure isolation)

### Changed
- Stage repo-task fixture copies before reserving/publishing the workspace.
  Failed copies can be retried; pre-existing and concurrently created destinations
  remain untouched. Retain and report failed staging trees without recursive cleanup.
- Added deterministic copy-failure and foreign-destination regressions.

## 2026-10-13 (atomic hardware evidence publication)

### Changed
- Publish hardware evidence through an exclusively created sibling temporary file
  and atomic replacement, preserving existing evidence and completed run records
  on write/replace failure. Clean up only the owned temporary file.
- Added partial-write and replace-failure regressions with and without old evidence.

## 2026-10-13 (platform-independent nesting-limit regressions)

### Changed
- The decoder nesting limit follows the interpreter's C stack, so a document
  that raises `RecursionError` on macOS decodes on the Linux CI runner and then
  fails the later JSON-object check instead. The nesting regressions now inject
  the decoder failure through a shared test fixture instead of relying on a
  fixed depth. Reader behavior is unchanged: either way the input is rejected
  with a domain error.

## 2026-10-13 (manifest shapes and JSON input errors)

### Changed
- Manifest loading rejects non-table pack sections, non-table-array cases and
  non-string inline prompts through existing pack errors; empty prompts remain
  valid.
- Scoring schema and run metadata readers normalize invalid UTF-8 and excessive
  JSON nesting to their domain errors without including input contents.
- Loader and CLI regressions cover rejection before output/model calls and
  metadata report failures. No benchmark runs were started.

## 2026-10-13 (Ollama generate completion contract)

### Changed
- `ollama-generate` validates the nonstreaming response before publishing
  output or metrics: an object with `done: true`, a string `response`, no
  `error` key, and native metrics that are null/absent or integers between 0
  and `2**53 - 1`. Non-object, non-JSON, backend-error, incomplete and
  wrong-typed 200 responses fail one case with empty scoring output and unset
  metrics; the raw response artifact keeps the payload and later cases run.
- HTTP error responses no longer publish output text or metrics from their body.
- A completed empty-string answer stays valid. MockTransport and CLI
  regressions cover each shape and the following successful case.

## 2026-10-13 (strict manifest identifiers)

### Changed
- Pack, case, fixture, fixture-reference and verifier environment names now
  require full-string grammar matches. Trailing line breaks and other control
  characters are rejected during manifest loading before output creation.
- CLI regressions cover TOML-escaped control characters in every role; legal
  hyphen/underscore identifiers and bundled packs retain existing behavior.

## 2026-10-13 (atomic run metadata publication)

### Changed
- Run metadata is validated and serialized before staging a unique sibling file
  and atomically replacing `run-metadata.json`. Failed writes or replacement
  preserve existing provenance and clean up only the call's temporary file.
- Regression tests cover partial writes, replacement failure, serialization and
  validation errors, successful publication, and unrelated temporary files.

## 2026-10-12 (nonstream completion contract)

### Changed
- Nonstream OpenAI-compatible responses validate completion and usage shapes
  before publishing output or metrics; malformed/backend-error success responses
  fail one case while retaining diagnostic payloads and allowing later cases.
- Empty-string and explicit null completions remain valid; regression fixtures
  cover malformed JSON/envelopes/messages/usage and subsequent successful calls.
- Nonstream usage counts are bounded to the interoperable JSON integer range
  (0 through `2**53 - 1`) so oversized counts cannot crash result reporting.
  JSON parser/serialization limits retain raw text and fail only that case.

## 2026-10-12 (comparison metric isolation)

### Changed
- Comparison metric medians in compare/report ignore decoded integers that
  cannot be represented as finite floats,
  preserving valid samples, row counts, and original diagnostic artifacts.
- Regression coverage includes huge signed integers, booleans, nonfinite values,
  mixed valid metrics and all-invalid groups. JSON integer digit-limit failures
  are reported as line-numbered parse errors.

## 2026-10-12 (verifier timeout cleanup)

### Changed
- Verifier budget expiry stops the original POSIX process group, with bounded
  terminate/kill escalation, output drain and immediate-process reaping.
- Synthetic regressions cover retained pipes, exited leaders and children that
  ignore termination after closing their output pipes.

## 2026-10-12 (patch fidelity)

### Changed
- Patch capture preserves line endings, final newlines and Git executable modes.
- Symlink capture preserves Git mode and literal targets without final newlines.
- Regression tests replay mixed symlink and regular-file changes with `git apply`
  and the fenced-patch executor, including file/symlink type transitions.

## 2026-09-11 (hosted Qwen3.8 Flash row and a readable notes column)

### Changed

- Added a hosted Qwen3.8 Flash one-shot wrap cell
  (`qwen38-flash-pi-openrouter-django-resume-030-medium`) to
  `data/agent-wrap-oneshot-results.json` (47 -> 48 rows). It passed in 3368.7s with
  60/60 Node tests, routed through OpenRouter pinned to the Alibaba provider with
  `reasoning.effort=medium`.
- Changed the static registry site's agent-wrap table so the per-run `notes`
  forensics are rendered inside a collapsed `<details class="cell-notes">` toggle
  instead of as inline cell text. The notes remain searchable because they are still
  part of each row's `data-search`, and the raw Markdown report is unchanged. Before
  this change the long notes made the wrap table effectively unreadable.

### Open Questions

- The hosted Alibaba Qwen3.8 Flash route is a runtime-and-format comparison against
  the local Flash-Next lane (different artifact, context, and serving stack), not
  artifact parity. A strict apples-to-apples speed comparison still needs a matched
  artifact or a documented serving-equivalence argument.

## 2026-09-10 (DeepSeek V4.1 Flash hosted one-shot campaign)

### Changed

- Added DeepSeek V4.1 Flash (`deepseek/deepseek-v4.1-flash` via OpenRouter) as a hosted
  agent-workflow target in `docs/model-targets.md`, benchmarked through the neutral Pi lane.
- Ran four `django-resume` one-shot Electron-wrap cells at thinking
  off/low/medium/high. All four passed, the first DeepSeek evidence on this benchmark
  and the first hosted sweep here where every thinking level passed. Wall times were
  1371.0s / 560.0s / 760.2s / 576.0s; the levels were genuinely distinct (0 / 28,303 /
  30,806 / 34,487 reasoning tokens); total OpenRouter spend was about $0.82.
- Curated the four cells into `data/agent-wrap-oneshot-results.json` (43 -> 47 rows) and
  updated the pinned counts in `tests/test_registry.py` accordingly.
- The host Electron install defect (D-040) is still active. No `ELECTRON_OVERRIDE_DIST_PATH`
  was set for this campaign, so each cell recovered its own Electron `dist/` (cached-zip
  unzip, reinstall, or copy from the starter). These cells therefore measure wrapping plus
  workaround ability, unlike the 2026-09-01/02 cells that ran behind the override.

### Open Questions

- DeepSeek V4.1 Flash has only a Pi/OpenRouter route here. Whether a Codex-CLI or
  Claude-Code-equivalent lane exists, so it can be compared harness-for-harness against the
  GPT-5.6 Sol and Opus 5 rows, is unresolved.
- Four cells at one workload on one host, one per thinking level, is a single sample each.
  Replication before treating any level as reliable is still outstanding.

## 2026-09-02 (static registry staging deployment)

### Changed

- Deployed the temporary read-only registry fallback at
  `https://benchmarks.staging.django-cast.com/` through the existing
  `just deploy-staging` delegation path. The first live snapshot contains 74
  runs and all 42 curated Django/Electron-wrap rows, including GPT-5.6 Sol and
  local open-weight Qwen3.8 rows.
- Deployed and verified a 108-run replacement snapshot, including the new
  Qwen3.8 27B Q4_K_M runtime control, restored compact Hetzner RTX 4000
  Gemma/Qwen strict-GGUF runs, and 17 reviewed
  but previously unindexed Atlas result directories. Public browser checks
  confirmed the shareable Hetzner/Gemma and Django Resume views, the raw-report
  link without an inline Markdown block, and the three normalized M4/M5/RTX
  host facets. The snapshot also contains 43 curated Django/Electron-wrap rows,
  including the failed split-host Qwen3.8 CUDA one-shot. Controller/public
  SHA-256 hashes matched for all three published
  files, HTTP redirected to HTTPS, and the Let's Encrypt certificate was valid
  through 2026-12-01.
- Kept the publication boundary to exactly `index.html`, `report.md`, and
  `snapshot.json`. A dedicated unprivileged service listens only on
  `127.0.0.1:10061`; Traefik owns the public HTTP-to-HTTPS redirect and a
  Let's Encrypt certificate for the staging hostname.
- Verified local/public health markers, exact controller-to-host SHA-256
  parity for all three files, security/no-cache response headers, and a second
  deployment with zero remote changes. The dynamic Django registry remains
  the preferred hosted architecture; this deployment does not add uploads,
  accounts, moderation, a hosted database, or an API.
- Removed the redundant inline, unrendered Markdown block below the generated
  tables. The page keeps a clearly labeled link to the portable raw
  `report.md` artifact.
- Made filter scope table-aware: choosing the agent-wrap table clears and
  disables benchpack-only host/runtime/pack/case facets, while choosing a
  benchpack table clears and disables agent-only outcome/target/harness/
  provider/thinking facets. Added a direct NVIDIA `desktop-django-wrap` quick
  view and an inline explanation that one-shot agent rows do not carry host
  metadata.
- Fixed the corresponding all-tables edge case: agent-only and benchpack-only
  facets no longer remain active as an impossible intersection. The last
  domain-specific selection wins and clears the opposing facet group; existing
  conflicting URLs are normalized by the last accepted scoped query parameter
  on load. Stale and duplicate values are ignored when selecting that winner,
  and choosing `All` resolves any residual conflict by clearing the rest of the
  changed facet's group.
- Prefer a discrete GPU model and VRAM for inferred host identity/display on
  CUDA machines, while retaining the original host label, hostname, platform,
  and hardware JSON as provenance. This keeps the Hetzner filter readable and
  avoids exposing a generic Linux image hostname as the primary host name.
- Group inferred Apple hosts by chip and memory rather than including the Mac
  form-factor label, so older `Apple M5 Max (64 GB)` rows and newer rows that
  additionally record `MacBook Pro` share one browse facet.
- Changed `just registry-site` to audit and report direct-child result
  directories with `run.jsonl` that are absent from the SQLite registry. It
  deliberately requires explicit import after review rather than automatically
  publishing every local run. This exposes the stale-index gap without
  weakening the hosted curation/privacy boundary; nested legacy and agent
  artifact trees without a top-level `run.jsonl` remain outside the audit.

### Open Questions

- How long the static fallback should remain active after the dynamic Django
  registry reaches a deployable submission/review slice remains undecided.

## 2026-09-02 (Qwen3.8 27B Q4 small-GPU fit and one-shot)

### Changed

- Staged and checksum-verified the exact pinned
  `Qwen3.8-27B-Q4_K_M.gguf` on the Hetzner GEX44. Repaired the rebooted host's
  NVIDIA kernel/userspace mismatch by installing the running kernel's headers,
  rebuilding the 595.84 DKMS module, and loading it before the benchmark.
- Added a same-GGUF 4K `runtime-sweep` control: 9/9 rows passed with
  13.23/13.15/13.09 median decode tok/s for short/medium/long. All model layers
  fit on the RTX 4000 SFF Ada, but with little VRAM headroom.
- Added one hard `django-resume` 0.3.0 Electron-wrap cell through Pi at explicit
  `reasoning_effort=medium`. Exact 256K context required an 8.5 GiB q8_0 KV
  cache in system RAM while weights stayed on the GPU. The run failed at the
  7,200.1-second cap with zero edits; decode declined from 7.50 tok/s at 2.3K
  context to 2.12 at 91.7K. The split-host topology is recorded explicitly:
  inference on Hetzner, harness/target/verifier on the M4 Studio via SSH
  loopback.
- Restored and verified the production vLLM, management, and Caddy services,
  public health/readiness responses, and the unauthenticated 401 boundary after
  the exclusive GPU window.

### Open Questions

- Whether a deliberately smaller provider context, such as 128K with lower-bit
  KV and limited model-layer offload, is a better throughput/quality tradeoff
  on 20 GB VRAM remains unmeasured. A larger-GPU 256K run is the cleaner way to
  preserve the exact agent contract.

## 2026-09-02 (shareable registry filters and canonical facets)

### Changed

- Added URL-backed static-site filters plus direct Django Resume one-shot,
  passing-only, and failed-only links. The URL updates in place as filters
  change and can be copied from the page.
- Made one-shot outcomes explicit with pass/fail/interrupted badges and a
  visible outcome breakdown. Expanded tables to the full viewport, allowed
  long cells to wrap, and retained horizontal overflow on narrow screens.
- Advanced the registry to schema version `4`. Runs, result rows, and curated
  agent-wrap rows now index canonical host/base-model identities and display
  labels beside raw provenance. Hardware-derived labels replace `studio`,
  `atlas.local`, and `darwin` as primary browse labels; quantization stays a
  separate facet, and optional explicit identity fields are supported for new
  run metadata.
- Closed review findings by honoring display-only overrides, preserving
  per-row identities in mixed-model imports, rejecting newer database schemas
  before mutation, rejecting blank or punctuation-only canonical ids, indexing
  canonical display text for search, and making scroll regions keyboard
  focusable with accessible labels. A targeted re-review then tightened
  comparison aggregation to keep two raw models on the same case in separate
  rows.

## 2026-08-31 (Qwen3.8 first local open-weight wrap pass)

### Changed

- Implemented the D-040 Electron precondition. Root cause pinned in a bare
  `npm i electron@40.8.5` scratch project: `npm install-scripts approve
  electron` writes `allowScripts` and still yields nothing, and `node
  install.js` directly or via `npm rebuild electron --foreground-scripts`
  prints nothing and exits 0 because the `@electron/get` download promise never
  settles. The three files in `dist/` ship inside the npm tarball rather than
  being a partial extraction. Fix is a canonical dist at
  `/Users/jochen/.cache/benchpack-electron/40.8.5/` plus an `electron ->
  Electron.app/Contents/MacOS/Electron` symlink, exported through
  `ELECTRON_OVERRIDE_DIST_PATH` and `ELECTRON_SKIP_BINARY_DOWNLOAD=1`.
  Validated by deleting `dist/` and `path.txt` and still reaching
  `smoke_exit=0 / health200=1 / root302=1 / resume200=1`. Environment only; no
  model code or verifier logic changed.
- Added Run C, `qwen38-pi-llamacpp-256k-off-prewarmed`, thinking off with the
  Electron fix. FAIL at the 7200s timeout, but `stage-backend` succeeded for
  the first time in the campaign. It died on two model-authored defects: an
  invented `desktop-dev-smoke` justfile target that passes the smoke flag as an
  env var while its own launcher reads argv, and a packaged smoke whose exit is
  bound solely to `did-finish-load` with no failure path.
- Added Run D, `qwen38-pi-llamacpp-256k-medium`, and recorded it as **the first
  PASS by a local open-weight model on this benchmark**. `pi_exit=0` after
  5570.0s, 53/53 Node tests, `app_served=1` with counters recounted from
  `verify-smoke.log` rather than read from `summary.txt`.
- Recorded that `reasoning_effort` is the decisive variable. Runs C and D are
  identical except for the reasoning level and differ in outcome; the
  uncontrolled `xhigh` default and both thinking-off cells failed, explicit
  `medium` passed. Added D-041 requiring every Qwen3.8 agentic cell to set it
  explicitly and label by the resolved value.
- Recorded the campaign's single cross-cutting pathology: all four defects are
  two model-authored components disagreeing about an interface on a code path
  the model never executed.
- Corrected an earlier catalog claim that no Qwen3.8 MLX conversion was found.
  `mlx-community/Qwen3.8-27B-{4bit,8bit,bf16}` (via `mlx-vlm`) and
  `lukaskremla/Qwen3.8-27B-*-MLX-TextOnly` (via `mlx-lm`) exist; neither has
  been preflighted. Also recorded the Qwen3.8 variant landscape (27B dense VLM,
  2.4T-A95B MoE, Flash-Next MoE VLM; no Qwen3.8-Coder exists) and the
  checksum-verified local Q8_0 and Flash-Next artifacts.
- Recorded that Homebrew llama.cpp build 10621 lacks the `qwen4exp` arch and a
  source build at `774ee0e` (build 200) provides it, for Flash-Next only. All
  27B cells used the Homebrew binary and later 27B cells should keep to it for
  parity.
- Corrected a factual overstatement in the existing Run B write-up. The claim
  that zero of its 93 bash commands contain `stage-backend` or `.stage/backend`
  was wrong: two do, a `cp` of the starter's script and a heredoc rewriting a
  test file. Neither executes anything, so the substantive finding stands, and
  the wording now says it never *executed* its acceptance criterion.

### Open Questions

- The PASS is unreplicated. A confirmation cell
  `qwen38-pi-llamacpp-256k-medium-rerun1` was in flight when this entry was
  written; its result is not yet recorded. Do not treat Qwen3.8-27B as
  reliably passing until it lands.
- Runs A and B predate the Electron fix, so the A/B-to-C/D improvement is
  partly environmental. A rerun of the thinking-off cell with the fix would
  isolate that, and Run C is a partial answer already (still FAIL).
- Run D carries the same latent no-failure-path smoke defect as Run C; its
  checks terminated because they succeeded. Whether the `medium` setting
  produces checks that can actually fail is untested.
- Whether `low` behaves like `medium` or like thinking-off on this workload is
  unknown; only `xhigh`, `medium`, and off have been run.

## 2026-08-31 (Qwen3.8 one-shot agent wrap campaign)

### Changed

- Added the first local open-weight Qwen3.8 rows to the hard one-shot
  `django-resume` Electron wrap benchmark: `qwen38-pi-llamacpp-256k-off` and
  `qwen38-pi-llamacpp-256k-high`, both on the studio M4 Max through
  `llama-server` build 10621 at 262k context with q8_0 KV cache and the
  `ggml-org/Qwen3.8-27B-GGUF` Q4_K_M artifact.
- Both cells failed. Each was killed by the 7200s runner timeout, each passed
  53/53 Node tests with a 37-38 file wrapper, and each died in the
  packaged-staging step without serving the app.
- Added `docs/benchmarks/django-resume-electron-wrap/qwen38-oneshot-20260831.md`
  as the curated campaign report, including the Run B transcript forensics and
  the Qwen3.6 comparison table.
- Added Qwen3.8 to `docs/model-targets.md` as the current local open-weight
  Qwen target. It reuses the `qwen3_5` architecture string and Qwen3.6-27B
  geometry, so it loads on existing llama.cpp and `mlx-lm` builds with no
  runtime upgrade, but 48 of its 64 layers are GatedDeltaNet linear attention
  with no KV cache, which confounds memory-pressure comparisons against
  Qwen3.6. Qwen3.6 stays as the continuity and trend baseline.
- Recorded D-039: new local-model one-shot wrap runs must pass `--pi-mode json`
  so a timeout-killed cell still retains a transcript. The thinking-off cell in
  this campaign was launched without it and lost its transcript on `SIGTERM`.
- Recorded the chat-template gotcha that `--reasoning-budget 0` does not
  disable thinking on this Qwen3.8 template; only
  `--chat-template-kwargs '{"enable_thinking":false}'` does.
- Recorded a post-hoc counterfactual for the high-thinking cell. Correcting
  only the model's invented `isStalePythonArtifact` signature, two lines with
  no other model code touched, and repairing the host Electron install by hand,
  made `npm run smoke:packaged` run end to end and serve
  (`smoke_exit=0 health200=1 root302=1 resume200=1`, `app_served=1` under the
  verifier's own gate). With the recorded 53/53 Node tests that output
  satisfies the pass criteria, so the distance to pass was a single defect. The
  recorded outcome for both cells stays FAIL; the counterfactual is a
  diagnostic, not a result.
- Recorded D-040 after confirming a host-level Electron install defect: npm
  11.19.0 gates Electron's postinstall while still exiting 0, and `node
  install.js` by hand produces only three files with no `Electron.app`, both
  reproduced with no model involved, while the cached zip is intact and a plain
  `unzip` yields the correct 275 MB `dist/`. A working Electron binary is now a
  stated precondition for a clean wrap cell, because otherwise the benchmark
  scores environment recovery as wrapping quality.

### Open Questions

- No Hugging Face revision pin and no local SHA-256 were captured for the
  Qwen3.8 Q4_K_M artifact. Both are needed before this lane can be promoted
  from runtime-and-format evidence to a strict same-GGUF or tri-host campaign.
- The host Electron install defect behind D-040 is confirmed but not fixed.
  Until it is, every wrap cell on this host partly measures whether the agent
  can work around a broken Electron install. Decide whether to fix the host,
  pin an older electron/npm pair, or pre-provision `dist/` in the runner before
  the next wrap campaign.
- Whether Qwen3.8 needs MLX and Ollama conversions before it can replace
  Qwen3.6 in the Apple Silicon MLX-vs-llama.cpp-vs-Ollama workflow is
  undecided. Only the llama.cpp lane is verified.

## 2026-07-01 (OfferWeave reference matcher)

### Changed

- Added `offerweave`, a dependency-trained Python reference package inside the
  billiger matcher fixture, with `clusterer.py` now acting as its verifier entry
  point.
- Replaced the singleton Python stub baseline with a learned public-train
  pair scorer and conservative rare-token graph clustering, then tightened the
  scorer with explicit variant features for colors, storage, dimensions, and
  pure numeric generation tokens. A follow-up same-shop negative merge veto
  plus full token-block candidate generation made the reference implementation
  pass the pack thresholds. A smaller storage cleanup now ignores sub-64GB
  values as storage-conflict evidence except in RAM/GPU categories and retunes
  the edge/merge thresholds. A follow-up merge-validation change scores sparse
  missing cross-cluster pairs on demand instead of treating them as automatic
  complete-link failures. Large-cluster graph cleanup then splits weakly
  connected overmerge tails. A separate visible-train pair-rank scorer improves
  `pair_scores.csv` without replacing the stronger clustering scorer. Finally,
  adjacent alpha-number and plus-family code reconstruction recovers model
  identifiers split by punctuation or whitespace. A later refinement strips
  non-German accent marks after umlaut handling, adds German/vendor color
  aliases, reconstructs long-prefix smartwatch/navigation codes, rejects
  connectivity-conflict merges, and preserves very strong graph edges during
  large-cluster cleanup when they do not cross clear variant conflicts. The
  latest refinements expand color aliases for remaining watch and phone
  merchant vocabulary, add semantic extraction for smartwatch band sizes, Apple
  M-chip generations, GPU `RTX ... Ti` forms, Samsung TV model aliases, phone
  `Pro+` variants, RAM speed/layout/form/latency specs, Garmin navigation
  traffic suffixes, DJI drone bundle variants, and notebook/tablet CPU SKUs.
  A smartwatch slice then added model-family aliases, semantic watch case-size
  tokens, and GPS/LTE/eSIM extraction. The next alias slice added Samsung
  Galaxy Tab, Apple iPad, Google Pixel, Samsung Galaxy S, Xiaomi Redmi/Poco,
  and Samsung Galaxy Buds model aliases, followed by Samsung tablet tier/SKU
  and Apple iPad chip/year/connectivity hard variant guards. The latest
  notebook slice adds Lenovo ThinkPad machine-type/order codes, Microsoft
  Surface EP2/size variants, Apple MacBook chip/year/order-code/size variants,
  and notebook family aliases. The latest slices add RAM manufacturer SKU
  guards for Corsair, Kingston, and G.SKILL kits; canonicalize decimal
  terabyte storage spellings; apply phone/tablet storage-conflict merge vetoes;
  split Apple Watch Ultra and Garmin Fenix/Instinct visible variants; and fix
  Samsung Tab FE+ detection by reading the raw title before `+` normalization.
  A follow-up phone slice adds iPhone generation/suffix aliases, Xiaomi Redmi
  non-Note and T-series aliases, POCO Pro/Ultra suffixes, Motorola Edge/Razr/Moto
  G aliases, and Samsung Galaxy S `+` detection from the raw title. Explicit
  product-code guards now also separate Philips Sonicare HX/series variants,
  De'Longhi ECAM model variants, and Samsung Q-series TV variants. The newest
  storage slice extends decimal/binary capacity canonicalization to 5 TB and
  10 TB spellings, then applies the storage-conflict merge veto to notebooks
  after hidden true-pair analysis showed the remaining conflict risk was small.
  The dependency-enabled training slice adds uv-managed `numpy`, `scipy`, and
  `scikit-learn`, fits a balanced logistic model over the existing extracted
  pair features, embeds the learned coefficients, first blends `0.20` of that
  logit into the established graph and pair-rank scores, then replaces it with a
  34-feature interaction model over the same cheap pair features. The latest
  training pass adds category-specific coefficient vectors for seven high-loss
  categories at blend `0.20`. A follow-up parser slice adds Samsung tablet
  Wi-Fi/cellular variant guards and Bosch mower SKU/bundle signals. The latest
  clustering slice relaxes complete-link merge validation after hidden
  diagnostics showed token/code/unit blocking already covers most true
  product pairs. It also adds Garmin `010-xxxxx-xx` article numbers for watch
  and navigation variants. Lenovo machine-type tightening and Samsung tablet
  enterprise/consumer hard labels were tested and rejected because they lowered
  aggregate verifier quality. The latest accepted slice adds a cluster-only
  signal lane for DJI Mic model/bundle aliases, camera aliases/variants, and
  Apple Watch band-family variants, then adds a GPU/RAM color-conflict veto
  after hidden true-pair analysis showed those color conflicts were unusually
  low-risk. An e-bike cluster-only frame-style parser and e-bike-only
  size-conflict veto then reduce Cube/Haibike frame-size overmerges after hidden
  true-pair analysis showed e-bike size conflicts were similarly rare. The
  latest RAM parser fix adds generic module-count aliases to explicit
  `N x MGB` kit layouts, preventing false layout conflicts between equivalent
  `2 x 16GB`, `2 pcs`, and dual-channel titles. The latest cluster-only slice
  adds Samsung tablet Enterprise Edition markers, Xiaomi/Redmi Pad model
  markers, Garmin DriveSmart/Alexa navigation markers, and Samsung phone
  Enterprise Edition markers so the clustering graph can split overmerges
  without changing `pair_scores.csv`. A follow-up bridge slice adds Samsung
  Galaxy Watch Ultra 2025 and Gigabyte RX 9070 Gaming aliases to recover
  marketing-name/code splits without adding broad GPU SKU hard conflicts.
  The latest smartwatch normalization maps Apple `S11` shorthand to Series 11
  and treats `5G` watch connectivity as cellular/LTE evidence, recovering
  Apple Watch SE/Series splits caused by merchant vocabulary.
  A follow-up marketing-alias slice adds Lenovo Idea Tab Plus/Pro aliases, XFX
  RX 9070 XT Swift/Quicksilver aliases, and Inno3D RTX 5070 Ti X3 OC aliases.
  An Oral-B iO Series 2 alias was tested and rejected because the combined
  cluster F1 gain came with weaker pairwise precision than the accepted set.
  Broad phone/notebook/watch color vetoes, narrow Lenovo/Microsoft notebook and
  Samsung watch color dimensions, Samsung S731/S936/S938 phone code bridges,
  and a visible-train `scikit-learn` logistic retrain over 211k token-blocked
  candidate examples were tested and rejected because they failed to improve the
  current hidden B-cubed frontier. An earlier broad Garmin DriveSmart
  no-traffic hard label was rejected, but the final narrower form that only
  marks bare DriveSmart titles after the `DriveSmartTM`/`66EU` model fix is now
  accepted.
  The large-cluster split size-step remains `1.2`, the cluster merge mean
  threshold is now `0.60`, the cluster merge minimum threshold is now `-1.25`,
  the guarded post-split remerge rank mean threshold is now `4.0`, and the
  cluster edge threshold is now `1.5`. A Samsung tablet correction treats FE+
  text as regular FE when X520 or 10.9-inch evidence contradicts the plus-size
  model. The latest accepted slice fixes Apple MacBook display-size parsing so
  `15-Core CPU` is not misread as a 15-inch MacBook, adds a global strong-code
  remerge pass that removed `22` split fragments, bridges Samsung Tab
  plus-tier and Apple iPad Air M4/2026 spellings, and recovers smartwatch
  shorthand case sizes such as `40, 2025`. A follow-up connectivity slice
  normalizes tablet `5G` as cellular/LTE evidence, and a narrow Samsung phone
  color splitter separates recognized raw color variants only when no
  unknown-color offers are present in the cluster. The latest parser slices add
  DJI Mic/Mic Mini component and bundle markers plus conservative e-bike model
  markers for Haibike, Cube, Fischer, Zundapp, and Adore titles. A final
  precision pass adds hard smartwatch case-size conflicts, Lenovo Idea Tab Pro
  SKU/RAM variant markers, and Samsung Odyssey G55C monitor SKU/diagonal
  markers. The newest accepted slice recognizes Samsung `titanium silver`
  phone color text, normalizes Garmin `DriveSmartTM`/`66EU` model spellings,
  marks bare DriveSmart navigation titles as no-traffic variants when no
  `MT-*` bundle is visible, and adds cluster-only GPU model/submodel markers
  for RTX `Ti`, RX `XT`, PNY RTX 5060 Ti fan/OC variants, and Zotac Twin Edge
  OC variants. A final realism correction removes curated `category_label`
  from the matcher runtime path: the reference now blocks by brand only, then
  uses token/code/unit candidate blocks capped at `500` offers, and replaces
  category-specific parser/scorer dispatch with deterministic title/brand
  category inference. A follow-up compact-form slice recognizes Samsung Watch
  `L705`/`L330`/`Watch8`, compact RTX/RX GPU strings, and DJI Mic/Avata family
  cues under the same no-curated-category contract. The newest accepted alias
  slice adds Huawei Watch GT and Lenovo Yoga Tab Plus model recovery. A RAM
  layout follow-up recognizes `32 GB: 2 x 16` style kit descriptions without a
  repeated module unit. Hidden verifier evidence: eval-pair AP `0.902046`,
  best hidden eval-pair F1 `0.831549`, eval-cluster precision/recall
  `0.951378` / `0.821800`, B-cubed F1 `0.855807`, pairwise cluster F1
  `0.831630`, runtime `38.441s`, combined score `78.862901`.
- Added the paper-style OfferWeave report under the product-offer benchmark
  docs, including what worked, what failed, and next clustering work.

### Open Questions

- B-cubed clustering remains the bottleneck. The package now passes the
  benchmark's `0.70` B-cubed / `0.20` pairwise thresholds and clears the
  reference pairwise cluster F1 goal of `0.80`, but it does not yet meet the
  reference goal of `0.95` B-cubed F1.

## 2026-06-28 (product offer clustering fixture)

### Changed

- Replaced the active `product-offer-matching` benchmark lane with a
  PriceRunner-derived product-offer clustering fixture sourced from the Kaggle
  `lakritidis/product-clustering-matching-classification` dataset mirror and
  the equivalent UCI archive. The implemented fixture now contains 10,003
  labeled training offers, 25,308 unlabeled hidden-test offers, and 20,000
  hidden eval pairs for precision/recall curves.
- Changed the measured cases from WDC pairwise matching to
  `cluster-pricerunner-python` and `cluster-pricerunner-rust`. Agents now edit
  `clusterer.py` or `clusterer.rs` and must output offer-level clusters plus
  eval-pair scores.
- Added `verify/score_clusters.py`, which reports B-cubed cluster metrics,
  pairwise cluster metrics, eval-pair precision/recall curves, average
  precision, offers per second, eval pairs per second, peak RSS, and a combined
  quality/throughput/memory score.

### Open Questions

- Live model results are needed before deciding whether the current pass
  thresholds are well calibrated. Treat pass/fail as secondary to the metric
  JSON and PR-curve artifacts while this lane is being calibrated.

## 2026-06-27 (product offer matching long-context timeout)

### Changed

- Raised the opt-in `product-offer-matching` external-agent harness timeout
  from 1200 to 3600 seconds for both Python and Rust cases after local
  Pi/Qwen3.6 long-context runs showed the embedded real-data fixture can exceed
  the previous pack-level timeout before the agent returns its JSON replacement
  payload.
- Updated the root README, pack README, product-offer design doc, and
  specification so the manifest, example Pi wrapper command, and long-context
  timeout rationale stay aligned.

## 2026-06-27 (product offer matching benchmark draft)

### Changed

- Added `docs/benchmarks/product-offer-matching/index.md` as a real-data-first design
  draft for an opt-in coding-agent benchmark where the model writes a
  deterministic product-offer matcher and the verifier scores hidden
  real-derived examples with positive-class F1.
- Prioritized inspecting Kaggle product matching/clustering leads and compact
  WDC Products before any synthetic fixture design. The much larger WDC Product
  Data Corpus remains a later candidate, and categorization datasets are kept
  separate from offer matching.
- Captured leakage controls for pairwise matching: offer-disjoint or
  unseen-entity splits by default, stripped product/cluster identifiers,
  non-leaking pair ids, verifier-owned hidden labels, explicit class prevalence,
  trivial baselines, and verifier JSON metrics.

### Open Questions

- Which inspected source has the best combination of clean matching labels,
  redistribution terms, compact fixture size, and non-trivial hard negatives:
  Kaggle or WDC Products?

## 2026-06-27 (one-shot registry normalization)

### Changed

- Added `data/agent-wrap-oneshot-results.json` as the curated normalized seed
  for hard one-shot `django-resume` agent-wrap results, with stable labels,
  explicit target, model, harness, provider, thinking, timing, diff,
  verification, artifact, and notes fields.
- Bumped the local SQLite registry to schema version `3` with an
  `agent_wrap_runs` table for those normalized one-shot rows. The table is
  imported by `benchpack registry agent-wrap import`, queried by
  `benchpack registry agent-wrap query`, and rendered into the static registry
  site plus `snapshot.json`.
- Updated `just registry-site` to import the curated agent-wrap dataset before
  rendering, so a fresh registry can still produce the one-shot comparison site
  even when no normal `run.jsonl` result directories are present.
- Kept the browser-side filters, now backed by SQLite data for result,
  harness, provider, model, thinking mode, and free-text search.

### Open Questions

- Decide whether future hard one-shot rows should be entered first as curated
  `agent_wrap_runs` seed rows, or produced directly by the neutral runner as a
  compact importable result bundle with equivalent normalized metadata.

## 2026-06-24 (Pipy one-shot agent wrap probe)

### Changed

- Added the first hard one-shot `django-resume` wrap row through Pipy's native
  tool-loop harness. The run used `/Users/jochen/projects/pipy` because
  `~/src/pipy` was absent, `openai-codex/gpt-5.5`, `--thinking off`,
  `--tool-budget 200`, a fresh disposable target checkout, and the
  desktop-starter prompt with absolute read-root paths.
- The Pipy run passed in 1003.5s with 35 changed files, 53 passing Node tests,
  and packaged smoke (`/health/` 200, `/` 302, `/resume/` 200). It is recorded
  as a separate harness lane from Pi and Codex CLI/yolo.

## 2026-06-23 (neutral one-shot agent wrap runner)

### Changed

- Added `scripts/run-agent-wrap-oneshot` as the neutral owner for hard
  from-scratch Django/Electron wrapping benchmarks that use the
  `desktop-django-starter` skill prompt and reference shell.
- Moved the default result root for new one-shot agent wrap runs to
  `results/agent-wrap-oneshot/<label>/` in this repository, leaving
  `desktop-django-starter/.bench-qwen36/` as historical scratch from the
  Qwen3.6 campaign.
- Recorded D-033 to make the ownership split explicit:
  `desktop-django-starter` owns the workload prompt/reference implementation,
  while `llm-benchpacks` owns benchmark orchestration, result artifacts, and
  curated run logs.
- Added `claude-yolo` as a hosted-agent runner mode for direct Claude Code
  one-shot runs. It uses Claude Code `--effort` values rather than a literal
  thinking-off flag, so low effort is the no/low-thinking lane for this runner.
- Added fresh neutral-runner one-shot results for Claude Code/Opus low and high
  effort, plus Codex CLI/GPT-5.5 low and high reasoning, all on isolated clones
  of the `django-resume` 0.3.0 source checkout.
- Added a fresh neutral-runner Pi/OpenAI Codex GPT-5.5 thinking-off retry
  against the same `django-resume` 0.3.0 target. This run completed normally in
  431.7s and passed Node tests plus packaged smoke, replacing the earlier
  interrupted Pi/off row as the representative off-thinking result while
  preserving the interrupted row as failure-mode evidence.
- Added a fresh neutral-runner Codex CLI/GPT-5.5 low-reasoning rerun for the
  same target. It completed in 438.3s and passed Node tests plus packaged smoke,
  making it the fastest direct Codex CLI current-target pass while retaining the
  earlier failed low-reasoning row as variance evidence.
- Added the actual direct-Codex no-reasoning comparison row,
  `model_reasoning_effort="none"`, after verifying that literal `off` is
  rejected by the API and `minimal` is incompatible with the active Codex tool
  set. The `none` one-shot run completed in 471.4s, passed Node tests, but
  failed packaged smoke before HTTP checks on an Electron install-integrity
  error, so it must not be conflated with the successful low-reasoning rerun.
- Added moderate-thinking one-shot rows for direct Codex CLI/GPT-5.5 and
  direct Claude Code/Opus 4.8. Codex `model_reasoning_effort="medium"` passed
  in 741.9s with 55 Node tests and packaged smoke. Claude Code `--effort
  medium` passed in 871.0s with 53 Node tests and packaged smoke after one
  transient Claude API 500 launch failure before edits.
- Added direct Claude Code/Sonnet 4.6 one-shot rows for low, medium, and high
  effort on the same `django-resume` 0.3.0 target. All three passed packaged
  smoke: low in 1136.1s, medium in 1554.8s, and high in 1276.6s. One initial
  low-effort launch hit a transient Claude 529 overload before edits and was
  discarded as infrastructure noise.

### Open Questions

- Historical `.bench-qwen36` artifacts remain in place for continuity. A
  separate migration/report-bundle pass can copy curated compact artifacts later
  if a clean archive is needed.
- Historical `.bench-qwen36/pi-openrouter*.ts` provider snippets were local
  scratch inputs. If those OpenRouter/Pi variants need reproduction, choose a
  `llm-benchpacks`-owned location for provider configuration, such as a
  dedicated helper option or a small ignored `config/providers/` file, before
  launching new runs.

## 2026-05-18 (hosted registry review follow-up)

### Changed

- Tightened the static fallback preflight so `just deploy-staging` fails clearly
  when the companion `ops-control` checkout lacks `deploy-benchmarks-static`.
- Aligned README registry examples on the default
  `registry/llm-benchpacks.sqlite` path used by the Justfile and hosted
  registry docs.
- Demoted stale static-first wording in the static fallback spec.
- Split the Django hosted-registry direction into concrete first implementation
  slices: scaffold/local commands, auth/email, submission/review MVP, and
  deployment.
- Clarified the Django PRD's settings package, development vs test email
  backends, and upload size/rate/CSRF open questions.

### Open Questions

- The companion `ops-control` static fallback deploy target is absent in the
  current checkout; the local shortcut now reports that clearly instead of
  failing later in `ops-control`.

## 2026-05-13 (hosted registry Django direction)

### Changed

- Chose a dynamic Django service as the preferred hosted registry direction for
  `benchmarks.staging.django-cast.com`, with this repository owning the app/API
  behavior, `ops-library` owning reusable deployment logic, and `ops-control`
  owning private staging configuration and secrets.
- Added `docs/registry-hosted-django-spec.md` for curated compact bundle
  ingestion, validation, quarantine/review state, operator approval, public
  browse pages, and read-only APIs over approved compact data.
- Reframed the static `benchpack registry site` path as a local/offline review
  tool and possible temporary read-only fallback rather than the target hosted
  architecture.
- Chose SQLite-first hosted app state after checking the deployed `nyxmon`
  pattern: uv-managed Django, migrations on deploy, persistent SQLite outside
  destructive source sync paths, Granian/systemd, and Traefik. PostgreSQL stays
  a migration option, not a first staging dependency.
- Recorded D-032 for the SQLite-first Django-not-Wagtail service choice and
  homepage/nyxmon-style deployment split.
- Reworked the hosted registry document into a clean PRD with product users,
  first-release scope, local dev server expectations, project layout, data
  storage, and deployment boundaries. Homepage and Nyxmon are now explicitly
  reference examples for mechanics only, not product dependencies.
- Added registered submitters to the product model: users can self-register,
  verify email ownership, submit compact bundles, and receive transactional
  email for account and submission/review events. Email-provider credentials
  are deployment secrets, while local development uses console email and tests
  use in-memory email.
- Clarified the hosted submission storage model: the existing directory-style
  bundle is the validation format, browser uploads can be archives of that
  format, SQLite JSON/text fields are the default store for compact payloads
  and validation/review state, and filesystem use is limited to temporary
  extraction or explicit retained-archive/audit needs.

### Open Questions

- The concrete Django app schema, auth/email implementation choice, validation
  worker shape, email provider settings, and `ops-library` deployment role
  still need implementation slices. Unauthenticated uploads and leaderboard
  ranking remain deferred.

## 2026-05-12 (staging deploy shortcut fix)

### Changed

- Updated the local `just deploy-staging` shortcut so it first reuses a
  complete generated static site (`index.html`, `report.md`, and
  `snapshot.json`) without requiring `registry/llm-benchpacks.sqlite`.
- Kept `just registry-site` as the explicit DB-backed generation command, and
  made `just deploy-staging` generate from SQLite only when the static site is
  absent or incomplete and the registry DB exists.
- Added an actionable no-site/no-DB failure path that points operators to
  `benchpack registry import`, bundle validation/import, `just registry-site`,
  and `just deploy-staging`.

### Open Questions

- No live deployment or benchmark run was performed for this shortcut fix.

## 2026-05-12 (hosted registry site spec)

### Changed

- Added `docs/registry-hosted-site-spec.md` for a static, curated hosted
  registry archive backed by the existing SQLite registry, bundle validation,
  and `benchpack registry site` export flow.
- Updated the active backlog to make the first sharing workflow a staging
  static site, with public uploads, hosted APIs, and leaderboard policy
  deferred.
- Chose `benchmarks.staging.django-cast.com` as the v1 staging hostname and
  kept deployment implementation ownership in `ops-control`.
- Added homepage-style local Justfile shortcuts for the staging archive:
  `just deploy-staging` delegates a complete existing `registry/site/` or
  regenerates it from SQLite before delegating to `ops-control`, while
  `just deploy-staging-existing` syncs an already generated static site only.

### Open Questions

- Live deployment remains an operator action in `ops-control`; no benchmark
  runs, generated registry site output, or raw artifacts are committed by this
  spec slice.

## 2026-05-12 (Gemma 4 26B A4B compact summary)

### Changed

- Added `docs/gemma4-26b-strict-gguf-trihost-summary.md` as the compact
  consumption path for the completed strict same-GGUF 26B A4B tri-host
  campaign.
- Cross-linked the new summary from the Gemma 4 target catalog and tri-host
  runbook so readers do not need to mine `docs/run-log.md` for the completed
  lane.

### Open Questions

- No new benchmark questions. Stronger repo-task quality remains mixed and
  opt-in as recorded in the campaign completion entry below.

## 2026-05-12 (Gemma 4 26B A4B tri-host completion)

### Changed

- Preserved the previously dirty M4 checkout in stashes, verified M4 clean at
  `20667e7`, copied the exact GGUF from M5, and verified SHA-256
  `88f4a13b0bb95f031a7fad973e10854122fb67ebc34d214d39a2f65053046abc`.
- Ran M4 direct smoke, `smoke-chat`, `runtime-sweep`,
  `endpoint-python-correctness`, and the default four-pack matrix with
  `llama-server --reasoning off` at 4K context. Serving/runtime was healthy;
  `endpoint-python-correctness` failed as model/task-quality evidence, while
  the default four-pack passed.
- Preserved the dirty Hetzner checkout at `38f2017` untouched by cloning a
  clean detached campaign checkout from a local git bundle at `20667e7`.
- Downloaded the exact GGUF directly on Hetzner, verified SHA-256, stopped
  production `llm.service` only for the exclusive GPU window, and confirmed the
  CUDA `llama-server` memory-fit at 4K context before running smoke/runtime and
  the default four-pack.
- Restored Hetzner production afterward and verified `/healthz/` 200,
  `/readyz/` 200 with `backend_available=true`, unauthenticated `/v1/models`
  401, no strict-lane listener, and GPU memory back near the production
  baseline.
- Pulled back only compact M4 and Hetzner artifacts:
  `run.jsonl`, `summary.md`, `hardware.json`, and `run-metadata.json`.
- Ran `benchpack compare` across M5, M4, and Hetzner runtime-sweep directories;
  prefill parity was `comparable` for short, medium, and long. Median total
  TPS was 106.99/87.58/72.51 short, 108.70/89.08/71.93 medium, and
  107.65/87.25/68.91 long for M5/M4/Hetzner.

### Open Questions

- Stronger repo-task quality remains mixed for this artifact: local M5 broader
  repo-task evidence was 2/5 deterministic verifier passes, and M4
  `endpoint-python-correctness` failed after a source mutation. Keep stronger
  coding-task packs opt-in for this lane.

## 2026-05-12 (Gemma 4 26B A4B M5 preflight)

### Changed

- Refreshed the Gemma 4 target catalog for the planned medium-model strict-GGUF
  campaign with `google/gemma-4-26B-A4B-it` and
  `ggml-org/gemma-4-26B-A4B-it-GGUF`.
- Downloaded the pinned `gemma-4-26B-A4B-it-Q4_K_M.gguf` artifact locally,
  verified SHA-256
  `88f4a13b0bb95f031a7fad973e10854122fb67ebc34d214d39a2f65053046abc`, and
  served it through local M5 `llama-server --reasoning off` at
  `http://127.0.0.1:18083/v1`.
- Ran local M5 preflight packs with ignored metadata:
  `smoke-chat`, `runtime-sweep`, `desktop-django-wrap`, `patch-from-failure`,
  `tool-json`, `endpoint-python-correctness`, `python-regression-fix`,
  `django-dashboard-regression-fix`, and `mini-project-completion`.
- Recorded the outcome in `docs/run-log.md` and
  `docs/gemma4-tri-host-runbook.md`: serving/runtime/format/default matrix
  evidence is healthy, while stronger repo-task evidence is mixed with 2/5
  deterministic verifier passes.
- Stopped before remote launch because the M4 checkout was dirty at `38f2017`;
  remote same-commit work should resume only after that worktree is preserved
  or intentionally synced.

### Open Questions

- Decide whether the next slice should preserve/sync the M4 worktree and run
  tri-host runtime evidence despite mixed local repo-task quality, or switch to
  a different Gemma 4 artifact before spending remote machine time. Superseded
  later on 2026-05-12 by the tri-host completion entry above.

## 2026-05-12 (direct-edit payload validation)

### Changed

- Hardened `examples/external-agent/openai-direct-edit-agent.py` so it
  validates the complete direct-edit `files` array before writing replacement
  content into the prepared workspace.
- The wrapper now rejects duplicate paths and still rejects disallowed or
  unsafe paths before any file is mutated.
- If a filesystem write fails after application begins, the wrapper restores
  original file contents on a best-effort basis and reports the failed model
  call through the existing safe telemetry line.
- Kept this as wrapper-owned output-contract behavior: no benchpack manifest
  fields, adapter schemas, result rows, default helper matrices, or runner raw
  artifacts changed.
- Updated README, specification, architecture, external-agent example docs, and
  the implementation backlog.

### Open Questions

- Live structured-output evidence still needs an endpoint that supports
  `response_format.type = "json_schema"`; this hardening only reduces partial
  mutation risk for wrapper-owned direct-edit runs.

## 2026-05-12 (registry static site browse filters)

### Changed

- Extended `benchpack registry site --db <sqlite> --out <site-dir>` so the
  generated `index.html` includes browser-side filters over the already-rendered
  static tables.
- The local static view can now filter generated rows by free-text search,
  table type, pack, case, host, runtime, model, and quantization without
  contacting a server or opening the SQLite database.
- Extended `snapshot.json` case-metric rows with compact host, runtime, and
  model metadata copied from indexed run rows so local review tooling can apply
  the same browse dimensions to case-metric data. This is an additive
  extension; `snapshot.json` schema version `1` is retained because no
  existing field shape changed.
- Kept the export read-only and SQLite-only: it still does not require source
  result directories, read raw/workspace/task/verify/patch/model-call
  artifacts, mutate the database, or contact endpoints.
- Updated README, specification, architecture, and implementation backlog docs.

### Open Questions

- Hosted upload/review, broader hosted APIs, and public leaderboard policy
  remain deferred until there is a concrete sharing workflow.

## 2026-05-12 (registry site snapshot JSON)

### Changed

- Extended `benchpack registry site --db <sqlite> --out <site-dir>` to write
  `snapshot.json` alongside `index.html` and `report.md`.
- The static JSON snapshot contains schema version `1`, the registry schema
  version, generation time, source database name, compact run metadata,
  comparison-matrix rows, case-metric rows, and the report path. Nested
  comparison and case-metric rows include `run_id` so labels do not need to be
  unique for consumers to join them back to `runs`.
- Kept the export SQLite-only and read-only: it still does not require source
  result directories, read raw/workspace/task/verify/patch/model-call
  artifacts, mutate the database, or contact endpoints.
- Updated README, specification, architecture, and implementation backlog docs.

### Open Questions

- Hosted upload/review and broader public browse/API workflows remain deferred
  until there is a concrete sharing workflow.

## 2026-05-11 (direct-edit telemetry request-shape labels)

### Changed

- Extended the safe external-agent model-call telemetry allowlist with
  `response_format`, `token_budget_field`, and `finish_reason`.
- Updated `examples/external-agent/openai-direct-edit-agent.py` to write those
  labels for its harness-owned OpenAI-compatible chat call while still omitting
  prompts, responses, request bodies, headers, URLs, and credentials.
- Updated `summary.md` and `benchpack report` model-call tables to surface the
  new labels when present, so direct-edit JSON-object/structured-output runs
  can be reviewed for request shape and truncation behavior from safe
  summaries.
- Updated README, external-agent example docs, specification, architecture,
  benchpack format docs, and the implementation backlog.

### Open Questions

- Structured-output (`json_schema`) live evidence still needs an endpoint that
  supports that request mode; this change only improves safe telemetry for the
  next opt-in evidence run.

## 2026-05-11 (tool-json pack)

### Changed

- Implemented the previously reserved `json-schema` prompt-output scoring mode
  with a compact stdlib validator for pack-local schema files.
- Hardened `const` and `enum` comparisons so JSON booleans do not alias JSON
  numbers through Python's `True == 1` and `False == 0` equality behavior.
- Added the bundled `tool-json` pack with two non-streaming chat cases:
  `strict-object` and `tool-call-arguments`.
- Kept the pack endpoint-only and formatting-focused. It scores raw JSON
  adapter output text and does not exercise native tool-call request or
  response fields.
- Documented that failed `json-schema` scoring envelopes may include an
  `error` string in `run.jsonl`.
- Updated README, specification, architecture, benchpack format docs, and the
  implementation backlog.

### Open Questions

- Live runs should determine whether `tool-json` is useful enough to include
  in helper pack sets. It is not a default-matrix promotion.

## 2026-05-11 (registry site comparison matrix)

### Changed

- Extended `benchpack registry site --db <sqlite> --out <site-dir>` with a
  comparison matrix in `index.html`.
- The matrix is derived from schema-version-2 indexed `result_rows` and shows
  per-run/per-case median wall time, TTFT, decode TPS, total TPS, prompt
  tokens, cached prompt tokens, output tokens, and scoring pass counts.
- Kept the export read-only and SQLite-only: it still does not require source
  result directories, read raw/workspace/task/verify/patch/model-call
  artifacts, mutate the database, or contact endpoints.
- Updated README, specification, architecture, and implementation backlog docs.

### Open Questions

- Hosted upload/review, richer public browsing, and leaderboard policy remain
  deferred until there is a concrete sharing workflow.

## 2026-05-11 (mini project-completion pack)

### Changed

- Added the opt-in bundled `mini-project-completion` repo-task pack.
- The pack contains a tiny stdlib notes CLI project fixture and one
  `complete-notes-cli` case that asks for a fenced unified diff over
  `notes/store.py` and `notes/cli.py`.
- Verification remains deterministic and stdlib-only, with visible and hidden
  parser, tag summary, tag filtering, CLI output, and source-vs-workspace patch
  checks.
- Kept runner semantics, result schema, default matrix behavior, and tmux pack
  sets unchanged. This is a project-completion prototype, not default-matrix
  evidence.
- Updated README, specification, architecture, benchpack format notes,
  implementation backlog, and benchmark research docs.

### Open Questions

- Live endpoint or agent runs should determine whether this tiny
  project-completion pack adds useful signal before adding larger project-level
  fixtures, diagnostic verdict fields, or resource-aware scoring.

## 2026-05-11 (registry normalized-row query)

### Changed

- Added `benchpack registry query --db <sqlite>` as a read-only local JSON
  query over schema-version-2 normalized registry rows.
- The command supports run-id/label selection plus exact indexed filters for
  pack, case, adapter, model, host label, runtime name, model quantization,
  adapter `ok`, deterministic `scoring.passed`, and row limit.
- Kept the query bounded to SQLite `runs` and `result_rows` columns. It does
  not require source result directories, read artifact files, contact
  endpoints, infer missing metadata, or create hosted upload/review/API state.
- Updated README, specification, architecture, decisions, and implementation
  backlog docs.

### Open Questions

- Hosted query APIs, public browse/comparison views, authenticated
  upload/review, and leaderboard policy remain later result-registry work tied
  to a concrete sharing workflow.

## 2026-05-11 (registry duplicate inspection)

### Changed

- Added `benchpack registry duplicates --db <sqlite>` as a read-only local
  duplicate inspection command.
- The command groups imported registry runs by identical indexed
  `run_jsonl_sha256` values and prints run ids, labels, row counts, import
  times, and result-directory identities for duplicate groups.
- Kept registry import idempotency unchanged: re-importing the same result
  directory updates that path's row, while the duplicate command only reports
  distinct imported result-directory identities with byte-identical
  `run.jsonl` artifacts.
- Updated README, specification, architecture, and implementation backlog docs.

### Open Questions

- Hosted upload/review, moderation states, and automatic duplicate policy
  remain later result-registry work tied to a concrete sharing workflow.

## 2026-05-11 (repo-task source-mutation labels)

### Changed

- Split the report-only failed repo-task mutation label into
  `failed-source-mutation` and `failed-non-source-mutation`.
- The classifier still reads only existing `run.jsonl` fields and patch
  artifacts. Generated/cache paths such as `__pycache__`, `.pytest_cache`, and
  binary cache suffixes do not count as source mutations.
- Updated `summary.md` and `benchpack report` count tables to include the new
  labels while keeping `run.jsonl` unchanged.
- Updated README, specification, architecture, and implementation backlog docs.

### Open Questions

- Keep further reporting/schema work tied to concrete direct-edit review gaps;
  no new durable result fields were added in this slice.

## 2026-05-11 (direct-edit JSON-object Ollama evidence)

### Changed

- Ran the explicit `coding-tasks-external-agent` pack set locally on M5 against
  Ollama `qwen3-coder:latest` with
  `examples/external-agent/openai-direct-edit-agent.py`.
- The direct-edit wrapper task calls used Ollama's OpenAI-compatible
  `/v1/chat/completions` path with `--response-format json_object` and
  `--max-tokens 8192`; the normal pre-task benchmark adapter remained
  `ollama-generate`.
- All three wrapper model calls produced valid safe telemetry with `ok=true`
  and wrote allowed workspace files.
- Deterministic verifier outcomes were mixed: `patch-from-failure-external-agent`
  passed; `python-regression-fix-external-agent` and
  `django-dashboard-regression-fix-external-agent` failed with non-empty source
  mutations.
- Updated the active implementation backlog and run log. Generated
  `results/*` and local `metadata/*.json` artifacts remain ignored.

### Open Questions

- The two mutation-visible failures may justify sharper direct-edit failure
  analysis if a concrete review question appears.
- Structured-output (`json_schema`) live evidence still needs an endpoint that
  supports that request mode.

## 2026-05-11 (repo-task aggregate report counts)

### Changed

- Added an aggregate all-runs row to `benchpack report`'s
  `Repo-Task Outcome Summary`, above the existing per-run count table.
- The aggregate uses the same report-only labels as the per-run table:
  `passed`, `failed-no-mutation`, `failed-with-mutation`,
  `failed-unknown-mutation`, and `other`.
- Kept `run.jsonl` unchanged. Counts are still derived from existing row fields
  and patch artifact sizes through the safe result-directory boundary.
- Updated README, specification, architecture, and implementation backlog docs.

### Open Questions

- Live direct-edit external-agent evidence still needs configured endpoint
  access; no `BENCHPACK_*` or `OPENAI_*` token was present in this shell.

## 2026-05-11 (repo-task outcome counts)

### Changed

- Added report-only per-run `Repo-Task Outcome Summary` count tables to
  `summary.md` and `benchpack report`.
- The new count table aggregates existing repo-task outcome labels:
  `passed`, `failed-no-mutation`, `failed-with-mutation`,
  `failed-unknown-mutation`, plus `other` for future report-only labels.
- Kept `run.jsonl` unchanged. Counts are derived from existing row fields and
  patch artifact sizes through the same safe result-directory boundary as the
  detail `Repo-Task Outcomes` table.
- Updated README, specification, architecture, and implementation backlog docs.

### Open Questions

- Direct-edit external-agent evidence still needs live opt-in runs against a
  stronger configured endpoint/model before any default-matrix promotion.

## 2026-05-11 (direct-edit token budget field)

### Changed

- Added `--token-budget-field` to
  `examples/external-agent/openai-direct-edit-agent.py`.
- The wrapper still defaults to sending `--max-tokens` as `max_tokens` for
  local OpenAI-compatible servers, but operators can opt into
  `max_completion_tokens` for endpoints or models that require that newer
  OpenAI-style chat-completions field.
- Updated README, external-agent example docs, specification, and
  implementation backlog docs. No benchpack manifest, adapter schema, result
  row, or default matrix behavior changed.

### Open Questions

- Live direct-edit evidence still needs a configured endpoint/token and remains
  explicit opt-in. This shell had no configured API token, so this change only
  prepares the larger-budget compatibility path.

## 2026-05-11 (direct-edit JSON-schema hook)

### Changed

- Added an opt-in structured-output request hook to
  `examples/external-agent/openai-direct-edit-agent.py` via
  `--response-format json_schema`.
- JSON-schema mode sends OpenAI-style
  `response_format = {"type":"json_schema"}` with a strict full-file
  replacement payload schema and a prompt-derived enum for allowed edit paths.
- The wrapper now reports explicit assistant refusals from chat-completion
  responses before edit-payload parsing.
- Updated README, external-agent example docs, specification, implementation
  plan, and benchmark research notes. The wrapper default remains a plain
  non-streaming chat-completion request, and `coding-tasks-external-agent`
  remains opt-in.

### Open Questions

- Live direct-edit evidence still needs a follow-up run against an endpoint
  that supports JSON mode or structured outputs. Keep any such run opt-in and
  do not promote the external-agent pack set from request-shape support alone.

## 2026-05-10 (direct-edit JSON-mode hook)

### Changed

- Added an opt-in JSON-mode request hook to
  `examples/external-agent/openai-direct-edit-agent.py` via
  `--response-format json_object`.
- The wrapper's default request remains unchanged. JSON-object response
  formatting is sent only when an operator explicitly selects it for an
  endpoint that supports OpenAI-style `response_format`.
- Added focused request-body tests and updated the external-agent example docs
  and README usage notes.

### Open Questions

- Live direct-edit evidence still needs a follow-up run against a supported
  endpoint to see whether JSON mode reduces non-JSON assistant edit payloads.
  Keep `coding-tasks-external-agent` opt-in until deterministic verifier
  outcomes justify a broader recommendation.

## 2026-05-10 (Endpoint correctness backlog closure)

### Changed

- Closed the stale endpoint-only correctness follow-up in the active backlog.
  The `endpoint-python-correctness` `0.2.0` pack already has live
  strict-GGUF validation across M5, M4, and Hetzner after the recount-capable
  fenced diff apply path landed.
- Updated the implementation plan, README, and benchmark research notes to
  distinguish that narrow successful Qwen3.6 strict-GGUF evidence from any
  broader helper/default-matrix promotion decision.
- Kept `endpoint-python-correctness` as an explicit opt-in pack. The default
  four-pack helper matrix remains `smoke-chat`, `runtime-sweep`,
  `desktop-django-wrap`, and `patch-from-failure`.

### Open Questions

- Future endpoint-only work should be tied to a new endpoint, model, or
  promotion question. The current Qwen3.6 strict-GGUF evidence no longer needs
  another validation rerun. This supersedes the previous 2026-05-10
  endpoint-correctness open question about choosing another endpoint, tighter
  prompt wording, or a broader replacement contract for this already-validated
  lane.
- Broader direct-edit external-agent output-contract work remains the next
  more concrete agent-shaped correctness slice.

## 2026-05-10 (Backlog grooming after Qwen3.6 helper)

### Changed

- Groomed the active implementation backlog after the Qwen3.6 strict-GGUF
  helper preset landed. The queue now separates completed evidence posture from
  concrete next slices and parked non-actions.
- Marked the exact Qwen3.6 27B strict-GGUF lane and current Gemma 4
  strict-GGUF lane as sufficient for their current four-pack questions unless a
  new artifact, runtime, host, or operational question appears.
- Kept `endpoint-python-correctness`, `coding-tasks`, and
  `coding-tasks-external-agent` explicit opt-in paths rather than default
  helper behavior.
- Refreshed the benchmark research backlog status date and evidence boundary to
  include the completed Qwen3.6 strict-GGUF helper/evidence state without
  promoting new research tracks.

### Open Questions

- The next direct-edit external-agent slice should be chosen only when there is
  a concrete output-contract experiment, such as JSON edit contract tightening,
  JSON-mode, a larger completion budget, or a stronger already-configured
  agent/model.
- `endpoint-python-correctness` follow-up remains explicit and should choose
  deliberately between a different endpoint, tighter prompt wording, or a
  broader replacement contract.
- Reporting polish should stay tied to a concrete review question and should
  not commit generated `results/*` artifacts unless a curated run-log entry
  explicitly calls for a small retained subset.
- Result registry work remains demand-driven until there is a concrete hosted
  sharing, review, query, or leaderboard workflow.

## 2026-05-10 (Qwen3.6 strict-GGUF helper preset)

### Changed

- Added an explicit `scripts/benchpack-tmux-matrix --preset
  qwen36-27b-strict-gguf` path for repeating the validated Qwen3.6 27B
  strict-GGUF four-pack lane.
- The preset supplies `--model qwen36-27b-q4km` and
  `--endpoint http://127.0.0.1:18082/v1` only when those options are omitted;
  explicit values override the defaults and remain visible in dry-run output.
- The helper's no-preset behavior is unchanged: non-preset runs still require
  `--model`, the default matrix remains `smoke-chat`, `runtime-sweep`,
  `desktop-django-wrap`, and `patch-from-failure`, and
  `endpoint-python-correctness` is not included unless an operator passes it
  explicitly as a positional pack.
- Updated the README, Apple Silicon runbook, Qwen3.6 strict-GGUF summary,
  specification, and implementation plan to document the scope and non-goals.

### Open Questions

- None for this helper slice. Broader Ollama, MLX, public API, and
  external-agent promotion decisions remain separate evidence questions.

## 2026-05-10 (Qwen3.6 strict-GGUF M4/Hetzner preflight)

### Changed

- Continued the dense Qwen3.6 strict same-GGUF lane after the local M5 recount
  preflight by running the same artifact on the remote M4 Studio first, then
  on the Hetzner CUDA host after M4 passed.
- Synced both remote repos from clean older commits to local commit `38f2017`
  and applied the current local recount runner worktree patch without
  overwriting dirty remote state. Both remote checkouts were clean before sync.
- Verified the exact `unsloth/Qwen3.6-27B-GGUF` file
  `Qwen3.6-27B-Q4_K_M.gguf` with SHA256
  `5ed60d0af4650a854b1755bd392f9aef4872643dc25a254bc68043fa638392a0` on M4
  and Hetzner. The M4 file was already present; the Hetzner file was
  downloaded from Hugging Face after a slow M5-to-Hetzner copy was stopped.
- Used `llama-server` with alias `qwen36-27b-q4km`, loopback port `18082`,
  4K context, f16 KV cache, prompt cache, `--parallel 1`, and
  `--reasoning off` on both remaining hosts.
- Ran only `smoke-chat` and `endpoint-python-correctness` on M4 and Hetzner,
  with ignored metadata under `metadata/` and compact result pullback only.
  Remote raw/workspace/patch/task/verify payloads stayed on the source hosts.

### Outcome

- M4 Studio passed both packs:
  `smoke-chat` wrote `ok=true`, contains scoring passed, and total TPS was
  10.39; `endpoint-python-correctness` wrote `ok=true`, `verify_exit=0`,
  `patch_bytes=1284`, and total TPS was 18.09.
- Hetzner passed both packs:
  `smoke-chat` wrote `ok=true`, contains scoring passed, total TPS was 10.93,
  and reported GPU memory around 16.5 GiB while the strict-lane server was
  active; `endpoint-python-correctness` wrote `ok=true`, `verify_exit=0`,
  `patch_bytes=1419`, and total TPS was 13.78.
- Hetzner production `llm.service` was stopped only for the exclusive GPU
  window and restored afterward. Final checks showed `llm`, `llm-mgmt`, and
  `caddy` active/enabled, public `/healthz/` HTTP 200, public `/readyz/`
  `backend_available=true`, unauthenticated public `/v1/models` HTTP 401, no
  strict-lane listener on port 18082, no matching temporary `llama-server`
  process, and GPU memory back near the production baseline at about 18.3 GiB.

### Open Questions

- The Qwen3.6 27B strict-GGUF lane now has tri-host load, smoke, and one
  deterministic endpoint-coding pass. A full four-pack matrix or default
  promotion remains separate work and should be scheduled only if this narrow
  evidence answers the immediate strict-parity question.

## 2026-05-10 (Qwen3.6 strict-GGUF tri-host four-pack)

### Changed

- Refreshed the active backlog queue after the narrow Qwen3.6 preflight and ran
  the full default four-pack matrix for the exact same strict-GGUF artifact:
  `smoke-chat`, `runtime-sweep`, `desktop-django-wrap`, and
  `patch-from-failure`.
- Used the same `unsloth/Qwen3.6-27B-GGUF` file
  `Qwen3.6-27B-Q4_K_M.gguf`, SHA256
  `5ed60d0af4650a854b1755bd392f9aef4872643dc25a254bc68043fa638392a0`, alias
  `qwen36-27b-q4km`, 4K context, f16 KV cache, prompt cache, `--parallel 1`,
  and `--reasoning off` on M5, M4, and Hetzner.
- Reused the existing recount-capable dirty worktree on M4 and Hetzner rather
  than pulling over it. The local M5 ran from commit `5e96f35` plus the current
  documentation-only backlog update.
- Ran helper dry runs before launch on all three hosts. Remote compact
  artifacts pulled back were limited to `run.jsonl`, `summary.md`,
  `hardware.json`, and `run-metadata.json`; remote raw, workspace, patch, task,
  and verify payloads stayed on their source hosts.

### Outcome

- All three hosts completed the four-pack matrix without command failures.
  Scored outcomes passed everywhere: smoke contains scoring, both
  `desktop-django-wrap` regex cases, and the `patch-from-failure`
  `fix-greeting` verifier.
- `runtime-sweep` wrote 9/9 `ok=true` measured rows on every host. Compare
  reported `prefill parity=comparable` for short, medium, and long.
- Median total TPS for `runtime-sweep`, M5 vs M4 vs Hetzner:
  short 25.04 vs 21.19 vs 14.44; medium 24.26 vs 21.39 vs 14.44; long 23.07
  vs 21.84 vs 14.31.
- Smoke total TPS was 15.30 on M5, 11.82 on M4, and 11.15 on Hetzner. Patch
  total TPS was 18.85 on M5, 13.64 on M4, and 12.17 on Hetzner, with
  `verify_exit=0` on all three.
- Hetzner production `llm.service` was stopped only for the exclusive GPU
  window and restored afterward. Final public checks showed `/healthz/` HTTP
  200, `/readyz/` HTTP 200 with `backend_available=true`, unauthenticated
  `/v1/models` HTTP 401, no strict-lane listener on port 18082, and GPU memory
  back near the production baseline at about 18.3 GiB.

### Open Questions

- The strict Qwen3.6 27B GGUF lane now has enough evidence to consider a
  helper/default recommendation for that exact artifact and runtime setup.
  Any such promotion should stay scoped and should not generalize the result to
  unrelated endpoint-only or external-agent lanes.

## 2026-05-09 (Hetzner API external-agent validation)

### Changed

- Corrected the NVIDIA/Hetzner benchmark path: this lane runs from the local
  `llm-benchpacks` checkout through the authenticated
  `https://llm.django-cast.com/v1` OpenAI-compatible API. It does not require
  Codex, Claude, Ollama, or this repository to be installed on the server.
- Added `examples/external-agent/openai-direct-edit-agent.py` as an opt-in
  external-agent wrapper for authenticated OpenAI-compatible chat endpoints,
  plus focused tests and example documentation.
- Fixed the wrapper's allowed-path bullet parser after the first launch exposed
  an over-escaped regex that prevented model calls.
- Ran the explicit `coding-tasks-external-agent` pack set against the Hetzner
  API with `BENCHPACK_HETZNER_OPENAI_TOKEN` loaded locally from
  `../llm-node-bare` via `direnv`.

### Outcome

- The authenticated `/v1/models` probe returned
  `Qwen/Qwen2.5-1.5B-Instruct`, and all three benchmark adapter rows were
  `ok=true`.
- The corrected wrapper rerun produced 0/3 deterministic verifier passes:
  `fix-greeting` and `fix-task-summary` reached the wrapper model call but
  failed before mutation because the assistant edit payload was not JSON
  (`fix-task-summary` also ended with `finish_reason=length`);
  `fix-dashboard-regressions` wrote all three allowed files but failed the
  verifier after introducing invalid dashboard code.
- The generated result directories remain ignored under
  `results/2026-05-09-hetzner-openai-direct-edit-20260509-170034-*`. Metadata
  files under `metadata/` remain ignored and record only the token environment
  variable name, not the token value.

### Open Questions

- The remote API wrapper may need a stronger JSON-output contract, endpoint
  JSON-mode support, a larger completion budget, or a different served model
  before this lane can separate model task quality from wrapper output-contract
  failures.

## 2026-05-09 (Qwen3.6 strict-GGUF M5 preflight)

### Changed

- Started the next strict same-GGUF Qwen3.6 lane with a narrow local M5
  preflight before spending M4 or Hetzner time.
- Used `llama-server` 9090 (`5757c4dcb`) with
  `unsloth/Qwen3.6-27B-GGUF` file `Qwen3.6-27B-Q4_K_M.gguf`, SHA256
  `5ed60d0af4650a854b1755bd392f9aef4872643dc25a254bc68043fa638392a0`,
  alias `qwen36-27b-q4km`, 4K context, f16 KV cache, prompt cache,
  `--parallel 1`, and `--reasoning off`.
- Ran `smoke-chat` and `endpoint-python-correctness` through `openai-chat`
  against `http://127.0.0.1:18082/v1`, with ignored metadata in
  `metadata/m5-qwen36-dense-llamacpp-strict-preflight-20260509-214623.json`.
- Changed the fenced repo-task executor to try `git apply --recount` before
  falling back to the standard apply path, then reran the same narrow M5
  preflight with ignored metadata in
  `metadata/m5-qwen36-dense-llamacpp-strict-preflight-20260509-215133.json`.

### Outcome

- The model loaded cleanly on the M5; `llama-server` reported all 65/65 layers
  offloaded to Metal, `thinking = 0`, 26.90B params, and no memory-fit
  reduction.
- `smoke-chat` passed with an `ok=true` row.
- `endpoint-python-correctness` reached the adapter and produced a non-empty
  workspace mutation, but deterministic verification failed. The raw response
  used the requested `diff` fence and contained a plausible full fix, but the
  unified-diff hunk counts were inconsistent. `git apply` accepted a partial
  edit, leaving `reorder_list()` without a body and causing a syntax error.
- With `git apply --recount`, the rerun applied the complete model diff:
  `endpoint-python-correctness` passed with `verify_exit=0`,
  `patch_bytes=1284`, and all visible and hidden verifier checks passing.
- The server was stopped after the run, and no listener remained on TCP port
  18082.

### Open Questions

- Superseded by the 2026-05-10 entry above: the same-artifact M4 and Hetzner
  narrow preflights now also pass `smoke-chat` and
  `endpoint-python-correctness` with the recount-capable runner.

## 2026-05-09 (direct-edit external-agent M4/M5 validation)

### Changed

- Ran the explicit `coding-tasks-external-agent` pack set on the local M5 and
  remote M4 through Codex CLI 0.130.0 in OSS/Ollama mode after dry runs showed
  exactly the three direct-edit external-agent packs.
- Synced the clean M4 checkout from `2acd1b3` to the local commit `86d3194`
  before running; kept the NVIDIA target blocked. A follow-up preflight
  corrected the SSH user to `root@llm.django-cast.com`, then clarified that the
  direct-edit external-agent NVIDIA leg should be driven from this machine
  through the Hetzner OpenAI-compatible API, not by installing Codex, Claude,
  Ollama, or this repo on the server.
- Kept generated artifacts ignored and local by default. Only compact M4
  `run.jsonl`, `summary.md`, `hardware.json`, and `run-metadata.json` files
  were pulled back; remote raw/workspace/patch/task/verify/model-call artifacts
  stayed on the M4.

### Outcome

- Apple hosts produced 2/6 deterministic verifier passes: `fix-greeting`
  passed on both M5 and M4.
- All six Apple adapter rows were `ok=true`, and all six external-agent
  telemetry records were valid and `ok=true`, so the failures were not
  endpoint, adapter, harness configuration, or telemetry blockers.
- Failure classes were mixed: M5 `fix-task-summary` and M4
  `fix-dashboard-regressions` were no-mutation task-quality failures; M5
  `fix-dashboard-regressions` wrote only generated `__pycache__` artifacts and
  no allowed source edit; M4 `fix-task-summary` made a partial source edit but
  still failed the owner-count verifier.

### Validation

- Documentation-only live-outcome update. `git diff --check` and
  `uv run pytest` passed; generated benchmark artifacts remain ignored and
  uncommitted.

### Open Questions

- `coding-tasks-external-agent` remains explicitly exploratory and opt-in.
  Before any helper/default promotion, the lane needs broader verifier-passing
  evidence and a deliberate answer for no-source-mutation versus partial-source
  mutation failure reporting.

## 2026-05-09 (endpoint replacement fallback live validation)

### Changed

- Ran one local M5 live validation of `endpoint-python-correctness` version
  `0.2.0` against the already-installed `qwen3-coder:latest` Ollama model
  through `ollama-generate`.
- Classified the outcome as a model output-contract failure, not an endpoint,
  adapter, executor, or verifier blocker: the adapter row was `ok=true`, but
  the model returned full replacement Python content inside a `diff` fence
  without unified-diff file paths and without the new explicit
  `*** Begin File: inventory.py` replacement marker.
- Recorded the outcome in `docs/run-log.md`,
  `docs/benchmark-research.md`, and `docs/implementation-plan.md` while
  keeping generated results, metadata, raw responses, workspace, patch, task,
  and verifier artifacts local and ignored.

### Outcome

- Local result directory:
  `results/2026-05-09-m5-max-qwen3-coder-endpoint-correctness-v020-20260509-161046`.
- The deterministic verifier again produced a meaningful fail signal:
  `patch_exists=true`, `patch_bytes=0`, all visible and hidden checks failed
  against the unchanged fixture, and `scoring.passed=false`.
- The explicit replacement fallback remains unproven for this baseline because
  the model did not emit the path-marked replacement block.

### Validation

- Documentation-only live-outcome update. `git diff --check` and
  `uv run pytest` passed; generated artifacts remain ignored.

### Open Questions

- Whether another already-available endpoint, stronger prompt wording, or a
  deliberately broader replacement contract is the right next endpoint-only
  correctness slice remains open. Helper/default matrix promotion remains
  deferred.

## 2026-05-09 (backlog active queue grooming)

### Changed

- Added a short active backlog queue to `docs/implementation-plan.md` so the
  next slices are visible without reading the full historical phase log.
- Kept the top priorities focused on live validation of
  `endpoint-python-correctness` version `0.2.0`, exploratory broader
  direct-edit external-agent comparison, and a later decision about whether the
  endpoint-correctness pack belongs in helper or default matrices.
- Explicitly deferred another broad Gemma 4 strict-GGUF runtime-only matrix,
  additional result-registry features, and larger research items until a new
  concrete runtime, model, host, reporting, or correctness question motivates
  them.
- Aligned `docs/benchmark-research.md` next-work ordering with the active queue
  while keeping candidate research tracks documented as research rather than
  implemented benchmark contracts.

### Validation

- Documentation-only grooming; no live benchmarks or generated artifacts were
  added.

### Open Questions

- The revised `endpoint-python-correctness` contract still needs live endpoint
  validation before helper/default matrix promotion.

## 2026-05-09 (registry bundle import)

### Changed

- Added `benchpack registry bundle import --db <sqlite> <bundle-dir>...` as a
  local offline ingestion path for received compact public bundles.
- The command validates every bundle with the existing manifest, hash,
  role/path, row, metadata, unlisted-file, UTF-8, and conservative secret-scan
  checks before opening SQLite, so malformed multi-bundle imports fail without
  partial database writes.
- Imported bundled runs use the normal registry indexing path, preserve the
  original run label from the bundle manifest, and use the bundled compact run
  directory path as the registry identity key.
- Kept the slice local and artifact-first: it does not mutate bundle contents,
  require source result directories, read omitted raw/workspace/task/verify
  artifacts, contact endpoints, or create hosted upload/review state.
- Updated README, specification, architecture, implementation backlog, and
  decisions to document the command and boundary.

### Validation

- Focused registry and CLI tests cover bundle import, original-label
  preservation, metadata indexing from bundled compact files, CLI dispatch, and
  all-input validation before database creation.

### Open Questions

- Authenticated upload/review, duplicate detection across bundle submissions,
  hosted moderation state, richer public browse/comparison views, optional
  query APIs, and public leaderboard policy remain later result-registry
  slices.

## 2026-05-09 (endpoint replacement fallback)

### Changed

- Added an explicit full-file replacement fallback to the default fenced
  repo-task executor. The runner still prefers unified diffs, but a fenced
  `diff` or `patch` block may now start with
  `*** Begin File: <repo-relative-path>` and end with `*** End File`; the
  runner writes only that path after the same workspace-boundary validation
  used by harness helpers, LF-canonicalizing text content before writing it.
- Kept malformed replacement blocks as task outcomes, not runner crashes:
  unsafe paths, empty content, directories, missing markers, and write failures
  leave the workspace unchanged, write deterministic task stderr, and still
  allow patch capture and verifier execution to classify the result.
- Bumped `endpoint-python-correctness` to version `0.2.0` and updated its
  prompt to prefer a unified diff while allowing the exact replacement block
  form for `inventory.py`.
- Updated README, specification, architecture, benchpack-format docs,
  implementation backlog, benchmark research notes, and decisions to document
  the explicit fallback and the remaining live-validation boundary.

### Validation

- Focused executor, manifest, and CLI tests cover successful replacement-file
  execution, workspace-escape rejection, missing-marker rejection,
  trailing-whitespace tolerance on the end marker, endpoint pack version/prompt
  contract, and end-to-end verifier pass through the replacement block path.

### Open Questions

- The revised `endpoint-python-correctness` contract still needs live endpoint
  validation before tmux-helper or default-matrix promotion.

## 2026-05-09 (registry static site)

### Changed

- Added `benchpack registry site --db <sqlite> --out <site-dir>` as the first
  static local view over an indexed registry snapshot.
- The command reads SQLite schema version `2` compact registry data, supports
  the same optional repeated `--run-id` or `--label` selectors as registry
  report, and writes `index.html` plus `report.md`.
- `index.html` contains dense run and case-metric tables from `runs` and
  `result_case_stats`, plus a link to the raw Markdown report. The
  `report.md` file is rendered through the existing registry-backed report
  path, so medians, warnings, cache rows, and `prefill parity` semantics remain
  aligned.
- Kept the site export read-only over benchmark evidence and the registry. It
  does not require source result directories, mutate the database, read
  raw/workspace/task/verify artifacts, inspect patch or model-call files, or
  contact endpoints. Existing output paths are refused unless `--force` is
  supplied.
- Updated README, specification, architecture, implementation backlog, and
  decisions to document the command and boundary.

### Validation

- Focused registry tests cover static export without source result artifacts,
  output overwrite refusal/`--force`, label selection, and CLI dispatch.

### Open Questions

- Authenticated upload/review, public browse and comparison views, optional
  query APIs, hosted deployment, richer filters, and public leaderboard policy
  remain later result-registry slices.

## 2026-05-08 (endpoint-python-correctness local validation)

### Changed

- Ran the first local M5 live validation attempt for
  `endpoint-python-correctness` against the already-installed
  `qwen3-coder:latest` Ollama model through `ollama-generate`.
- Classified the outcome as an endpoint apply/format failure, not a runtime
  blocker: the adapter row was `ok=true`, but the model returned replacement
  Python content inside a `diff` fence instead of an applicable unified diff
  with file paths, so the default fenced-patch executor rejected the patch and
  left the workspace unchanged.
- Recorded the outcome in `docs/run-log.md`,
  `docs/benchmark-research.md`, and `docs/implementation-plan.md` while
  keeping generated results, metadata, raw responses, workspace, patch, task,
  and verifier artifacts local and ignored.

### Outcome

- Local result directory:
  `results/2026-05-08-m5-max-qwen3-coder-endpoint-correctness-20260508-141233`.
- The deterministic verifier produced a meaningful fail signal:
  `patch_exists=true`, `patch_bytes=0`, all visible and hidden checks failed
  against the unchanged fixture, and `scoring.passed=false`.

### Validation

- `git diff --check` and the focused bundled-pack/CLI tests passed for this
  documentation-only outcome update.

### Open Questions

- Whether prompt wording, executor support for full-file replacement blocks, or
  a different local endpoint can elicit an apply-clean patch remains a later
  slice. Tmux-helper and default-matrix promotion remain premature after this
  single failed local endpoint attempt.

## 2026-05-08 (registry-backed report)

### Changed

- Added `benchpack registry report --db <sqlite>` as the first registry-backed
  report reproduction slice.
- The command reads SQLite schema version `2` registry rows, optionally filters
  by repeated `--run-id` or `--label`, reconstructs report inputs from indexed
  `result_rows.raw_json` plus stored hardware and run-metadata JSON, and reuses
  the existing Markdown report renderer.
- Directory-backed and registry-backed report medians, cache warnings, cache
  rows, and `prefill parity` statuses now share the same compare/report helper
  code.
- Kept the registry report read-only and compact-data-only. It does not require
  source result directories, mutate benchmark outputs or the database, read
  raw/workspace/task/verify artifacts, contact endpoints, or infer parity from
  missing metadata. Artifact-only model-call summaries are omitted, and
  repo-task patch byte counts render as unknown from registry-only data.
- Updated README, specification, architecture, implementation backlog, and
  decisions to document the command and boundary.

### Validation

- Focused registry/report tests cover rendering from SQLite after the source
  result directory is removed, run-id and label selection, missing selection
  errors, and CLI dispatch.

### Open Questions

- Public comparison explorer views, registry-backed artifact bundle selection,
  hosted ingestion, and richer UI filters remain later result-registry slices.

## 2026-05-08 (backlog grooming after endpoint validation)

### Changed

- Groomed planning docs after the endpoint-only correctness validation failure.
- Kept `endpoint-python-correctness` out of tmux helper pack sets and default
  matrix recommendations because the first local M5 run proved endpoint
  reachability but not apply-clean patch generation.
- Retired stale Phase 3 wording that still described repo mutation, verifier
  execution, and external-agent work as absent after those slices had landed.
- Refreshed Gemma 4 catalog and runbook language so the strict same-GGUF
  tri-host lane is described as completed evidence and future work points to
  service-shaped/authenticated remote campaigns or new target refreshes.

### Validation

- Documentation-only grooming; no new benchmark runs or generated artifacts
  were added by this slice.

### Open Questions

- Whether `endpoint-python-correctness` should tighten prompt wording, support
  replacement-file patches, or wait for another endpoint remains open.

## 2026-05-08 (endpoint-python-correctness pack)

### Changed

- Implemented the planned endpoint-only correctness pack as
  `endpoint-python-correctness` version `0.1.0`.
- The new pack runs through normal chat adapters and the existing default
  fenced-patch `repo-task` executor. It requires no `external-agent` harness.
- Added a tiny committed stdlib Python inventory fixture, a patch-only prompt
  for `inventory.py`, and a deterministic `verify-script` that checks visible
  SKU aggregation/reorder behavior plus a verifier-only edge dataset covering
  numeric-string quantities, blank SKUs, strict reorder threshold behavior, and
  input immutability.
- Documented the pack as the generic endpoint-only coding correctness signal
  pending local live validation, while leaving tmux-helper inclusion and any
  default matrix changes as later decisions.

### Validation

- Focused manifest and CLI tests cover bundled pack loading, prompt contract,
  default fenced-patch behavior, workspace mutation, patch capture, verifier
  output, and hidden-edge check execution.

### Open Questions

- Whether to add `endpoint-python-correctness` to a tmux helper pack set, and
  whether it should replace or sit beside `desktop-django-wrap` in future
  recommended matrices, remains a post-validation decision.

## 2026-05-08 (endpoint-only correctness pack backlog)

### Changed

- Added a planned Phase 4 / benchmark-design backlog slice for a simpler
  endpoint-only verifier-backed coding correctness pack.
- The planned pack should run through existing chat adapters with no
  `external-agent` dependency, use a tiny committed Python repo fixture, ask
  the model for one fenced unified diff or replacement-file patch, apply it
  through the existing fenced-patch repo-task executor, and score only through
  deterministic workspace mutation plus `verify-script` results.
- Recorded the intended interpretation boundary: use this future pack as the
  universal cross-host endpoint-only correctness signal, keep direct-edit
  external-agent packs as agent-workflow evidence, and treat
  `desktop-django-wrap` as prompt/format coverage rather than the primary
  correctness benchmark.

### Open Questions

- Exact pack id, fixture behavior, hidden-edge verifier checks, tmux helper
  inclusion, and whether it should replace `desktop-django-wrap` in the
  recommended default matrix remain implementation-slice decisions after local
  validation.

## 2026-05-08 (research backlog: bench360 / ds4 review)

### Changed

- Expanded the ProjDevBench section in `docs/benchmark-research.md` with
  upstream platform details from a 2026-05-08 review: 20 problems across 8
  categories, ~138-turn / ~4.81M-token per-problem averages, and the upstream
  combined `0.8 * execution + 0.2 * code-review` weighting. Recorded
  explicitly that this repo does not adopt the LLM-judged 0.2 component as a
  default scoring path.
- Added a new "Runtime And Serving Coverage Gaps" section in
  `docs/benchmark-research.md` capturing four research items derived from a
  2026-05-08 review of [bench360](https://github.com/slinusc/bench360):
  concurrent / Poisson multi-user serving, energy and cost-per-request,
  quantization as a first-class axis, and the deliberate position to keep
  using `openai-chat` for vLLM/TGI/SGLang/LMDeploy until a concrete missing
  metric forces a native adapter.
- Added a "Single-Model Runtime Watch Items" section noting
  [ds4](https://github.com/antirez/ds4) as a watch item only. Recorded that
  ds4 is reachable through the existing `openai-chat` adapter without runner
  changes, loads its GGUF artifact from
  [`antirez/deepseek-v4-gguf`](https://huggingface.co/antirez/deepseek-v4-gguf),
  is Metal-focused, alpha, and DeepSeek-V4-Flash-specific. A separate
  llama.cpp fork by the same author,
  [antirez/llama.cpp-deepseek-v4-flash](https://github.com/antirez/llama.cpp-deepseek-v4-flash),
  loads the same artifact, so a same-artifact ds4-vs-llama.cpp-fork
  comparison is in principle possible; the watch item stands on
  alpha/specialization grounds, not on absence of a second runtime. Disk-
  resident KV cache means `prefill parity = comparable` cannot be assumed for
  ds4 rows; the existing gate is driven by normalized prompt-token and
  cached-prompt-token medians, and `prefill_tps med` should be expected to
  render as `—` until those medians are shown to match in practice.

### Open Questions

- All design questions added with the new sections remain research-only and
  are not promoted into the existing "Next Work Ordering" until live
  evidence justifies them.
- No `run.jsonl`, adapter, pack manifest, CLI, or result-schema changes are
  implied by this backlog refresh; the runtime/serving and quantization
  fields discussed are explicitly conditional on future dedicated slices.

## 2026-05-08 (local result registry import)

### Changed

- Added `benchpack registry import --db <sqlite> <result-dir>...` as the first
  local result-registry implementation slice.
- The importer validates existing `run.jsonl` rows, optional `hardware.json`,
  and optional `run-metadata.json`, then writes a local SQLite schema version
  `1` with `runs`, `result_rows`, and `registry_meta` tables.
- Indexed run data includes canonical result-directory path, row count,
  `run.jsonl` SHA-256, pack ids/versions, adapters, models, endpoints, optional
  hardware/run-metadata JSON, and selected host/runtime/model fields.
- Indexed row data includes normalized pack/case/repetition, adapter/model/
  endpoint, `ok`, timing metrics, token metrics, scoring state, repo-task
  verifier status, and compact sort-keyed JSON re-encoding of the normalized
  row.
- Re-importing the same result directory updates the run row and replaces its
  indexed child rows, avoiding duplicate rows.
- Kept result directories canonical and untouched. The registry writes only the
  requested SQLite database and does not read `raw/`, inspect workspaces or task
  artifacts, generate reports, run compare, contact endpoints, or create public
  submission bundles.
- Updated README, specification, architecture, implementation backlog, and
  decisions to document the SQLite-first local index boundary.

### Validation

- Focused registry tests cover metadata indexing, absent optional metadata,
  normalized row fields, idempotent re-import, all-or-nothing multi-input
  validation, malformed row rejection, and malformed optional metadata
  rejection.
- CLI tests cover `benchpack registry import` dispatch and missing
  `run.jsonl` failure.

### Open Questions

- Public bundle/export format, secret scanning, provenance labels, hosted
  storage, registry-backed report reproduction, and comparison-explorer views
  remain later result-registry slices.

## 2026-05-08 (public result bundles)

### Changed

- Added `benchpack registry bundle create --out <bundle-dir> <result-dir>...`
  and `benchpack registry bundle validate <bundle-dir>` as the first compact
  public result-bundle slice.
- Bundle schema version `1` writes a directory containing
  `benchpack-bundle.json` and one `runs/run-NNN-<label>/` directory per source
  result. Copied files are limited to `run.jsonl`, optional `hardware.json`,
  optional `run-metadata.json`, referenced patch diffs, and safe model-call
  JSONL logs only when every non-empty line uses the allowlisted telemetry
  shape.
- Raw payloads, workspaces, normal task logs, verifier artifacts, and unsafe
  model-call logs are omitted by default. Omitted regular files safely below
  the result directory get byte-count and SHA-256 entries in the manifest.
- Bundles require a provenance label: `self-reported`, `operator-curated`, or
  `independently-reproduced`. Bundle manifests use bundle-relative paths and
  source directory names rather than canonical local absolute result paths.
- Creation and validation run offline and apply conservative checks for listed
  file hashes, row and optional metadata shape, unlisted files, disallowed raw/
  workspace/verify files, and obvious secret patterns.
- A follow-up review fix tightened bundle output safety so `--force` rejects
  both bundle-inside-source and source-inside-bundle layouts before deleting an
  existing output path. It also made bundle role validation shape-aware so
  case ids named `task`, `raw`, `workspace`, or `verify` do not falsely reject
  valid patch paths, hoisted model-call summary parsing, records malformed
  model-call log names as omitted unsafe logs, and converts non-UTF-8 copied
  artifact scans into `RegistryError`.
- Updated README, specification, architecture, implementation backlog, and
  decisions to document the public bundle boundary.

### Validation

- Focused registry tests cover compact artifact copying, omitted raw hashes,
  offline validation, unlisted-file rejection, and obvious secret rejection.
- Review-regression tests cover parent-output source preservation, reserved
  case names in patch paths, malformed model-call log omission, and non-UTF-8
  copied artifact failures during create and validate.
- CLI coverage exercises `registry bundle create` and `registry bundle
  validate`.

### Open Questions

- Authenticated upload/review, deeper secret scanning, size limits, duplicate
  detection, hosted storage, website ingestion, and registry-backed report
  reproduction remain later result-registry slices.

## 2026-05-08 (registry comparability indexing)

### Changed

- Added the first result-registry comparability indexing slice as SQLite schema
  version `2`.
- `benchpack registry import` now migrates schema-v1 databases in place and
  indexes nullable run-level comparability anchors from explicit
  `run-metadata.json`: comparison mode, comparison boundary, host label/repo
  commit, runtime endpoint/options, model artifact repo/file/revision/checksum/
  quantization, and operating-condition notes.
- Added `result_case_stats` rows for each imported run/pack-version/case with
  row counts, ok counts, prompt-token coverage/median, cached-prompt-token
  coverage/median, and prefill-TPS coverage/median.
- Follow-up review fixes keep `runs` table creation and migration on one
  declarative column list, run schema setup inside the import transaction, and
  document that empty-string comparability anchors are indexed as absent.
- Kept result directories and `run.jsonl` unchanged. The registry still writes
  only the requested SQLite database and does not infer parity from missing
  metadata, inspect raw/workspace/task/verify/model-call artifacts, contact
  endpoints, or generate reports.
- Updated README, specification, architecture, implementation backlog, and
  decisions to document schema version `2` and the comparability-indexing
  boundary.

### Validation

- Focused registry tests cover schema-v1 migration, schema-upgrade rollback on
  import failure, comparability-anchor indexing, repo-commit fallback,
  non-object runtime option handling, nullable empty-string anchors, per-case
  prompt/cache/prefill stats, idempotent replacement, and existing bundle
  behavior.

### Open Questions

- Registry-backed report reproduction, pairwise/group comparability views,
  endpoint-class normalization, hosted ingestion, and public browse UI remain
  later slices.

## 2026-05-08

### Changed

- Added report-only repo-task outcome summaries to `summary.md` and
  `benchpack report`.
- The new `Repo-Task Outcomes` table is derived from existing `run.jsonl`
  fields plus patch artifact sizes. It shows case, repetition,
  `repo_task.status`, verifier exit code, scoring result, patch byte count, and
  a compact outcome label: `passed`, `failed-no-mutation`,
  `failed-with-mutation`, or `failed-unknown-mutation`.
- Kept `run.jsonl` unchanged. Missing, absolute, escaping, or unreadable patch
  paths are treated as unknown mutation state in the report instead of being
  followed outside the result directory.
- Updated specification, architecture, README usage notes, implementation
  backlog, and benchmark research notes to make the report-only boundary
  explicit.

### Validation

- Focused summary/report tests cover passed-with-patch and failed-empty-patch
  repo-task rendering.
- Direct helper tests cover absolute, escaping, missing, non-file, missing
  patch, and malformed patch artifact paths, plus unknown-mutation,
  no-mutation, mutation-visible, and future-scoring-shape classification.
- Full validation is recorded in the implementation session notes.

### Open Questions

- Broader direct-edit external-agent campaigns can now use the report table for
  first-pass classification. A durable `run.jsonl` task-status field should
  wait until more live evidence shows the stable field shape.

## 2026-05-07 (direct-edit external-agent live validation)

### Changed

- Ran the M5-only `coding-tasks-external-agent` pack set with Codex CLI
  0.128.0 in OSS/Ollama mode against local `qwen3-coder:latest` after a dry
  run showed exactly `patch-from-failure-external-agent`,
  `python-regression-fix-external-agent`, and
  `django-dashboard-regression-fix-external-agent`.
- Confirmed the direct-edit prompt variants produce deterministic coding-task
  signal: `fix-greeting` and `fix-task-summary` passed their verifiers with
  non-empty workspace diffs, while `fix-dashboard-regressions` failed after
  Codex completed without mutating the workspace.
- Classified the dashboard failure as external-agent task-quality/no mutation,
  not Ollama reachability, pre-task adapter, tmux sequencing, external-agent
  argv routing, model-call telemetry, patch capture, or verifier
  infrastructure.
- Recorded that this is a material improvement over the earlier copied
  fenced-diff prompt evidence, where all three external-agent workspaces stayed
  unchanged.
- Kept generated result directories, metadata, raw payloads, workspaces,
  patches, task logs, verify artifacts, and model-call logs local/ignored.

### Validation

- Prerequisites were checked locally: Codex CLI 0.128.0, Ollama 0.20.5 server
  with 0.23.1 client warning, and `qwen3-coder:latest` Q4_K_M were available.
- `benchpack report` over the three generated result directories showed 2/3
  verifier passes and one valid safe external-agent model-call telemetry line
  per pack.
- The first launch with stamp `20260507-211205` stopped before benchmark output
  because the local ignored metadata file used an array for `notes`; after
  correcting that field to a string, the second dry run and launch produced the
  recorded result directories.
- The tmux session `bench-m5-codex-oss-direct-edit-20260507-211205` was absent
  after cleanup.

### Open Questions

- Current task logs plus patch and verifier artifacts were enough to classify
  this slice, but `repo_task.status` alone was not. A compact summary/report
  field for empty-vs-nonempty workspace diffs or task outcome classification
  would reduce manual artifact inspection before larger campaigns.
- Broader M4/M5/NVIDIA direct-edit comparison is now justifiable as
  exploratory evidence because at least one real external-agent fixture passed,
  but it should preserve this opt-in pack set and artifact policy.

## 2026-05-07 (result registry backlog)

### Changed

- Added a proposed result-registry and community-submission track to
  `docs/implementation-plan.md` under "Operational Track: Result Registry And
  Community Submission".
- Captured the design direction that local result directories remain canonical
  evidence first, while a future database starts as a validated index over
  existing artifacts.
- Scoped the future registry around normalized runs, rows, hardware, runtime,
  model artifact, pack/case, metric, scoring, provenance, and artifact
  reference data, with raw and large artifacts kept outside the relational core
  by default.
- Documented website staging: local/read-only registry views first,
  authenticated upload and review later, public comparison views after
  validation, and leaderboards only after comparability rules are explicit.

### Validation

- Documentation-only backlog update; no live benchmarks were run, no result
  artifacts were generated, and no schema or runner behavior changed.

### Open Questions

- Which storage backend should the first local registry use: SQLite for simple
  offline indexing, Postgres for early multi-user deployment, or an import
  abstraction that supports both?
- What is the minimal public bundle format that preserves provenance and
  report reproduction without leaking raw prompts, credentials, or local
  private workspace data?
- Which comparison views are more useful than a leaderboard for the first
  website release?

## 2026-05-07 (direct-edit external-agent prompts)

### Changed

- Updated the three bundled external-agent coding-task packs to direct-edit
  prompts: `patch-from-failure-external-agent`,
  `python-regression-fix-external-agent`, and
  `django-dashboard-regression-fix-external-agent`.
- Bumped those pack versions to `0.1.1` and changed descriptions so they no
  longer describe copied fenced-patch prompts. Fixtures, fixture refs,
  verifier scripts, `harness = { id = "external-agent", timeout_s = 900 }`,
  runner semantics, adapter APIs, result schemas, verifier behavior, tmux
  helper behavior, and default matrix behavior remain unchanged.
- The direct-edit prompts tell the external agent it is running inside the
  prepared repository workspace, restrict edits to the allowed repo-root source
  paths, forbid writing outside the workspace or editing tests, verifier files,
  prompts, README files, generated artifacts, task logs, raw payloads, patch
  artifacts, or metadata, and explain that the runner captures workspace
  changes after the external-agent task phase.
- Updated pack READMEs and source docs to preserve the evidence boundary: the
  external-agent set is opt-in, the runner still performs the normal pre-task
  adapter call, patch capture still happens after the external-agent task
  phase, and verifiers remain deterministic.

### Validation

- No live benchmarks were run for this implementation slice. No datasets were
  downloaded and no generated `results/*`, metadata, raw payloads, workspaces,
  task logs, model-call logs, secrets, or tokens were added.

### Open Questions

- The next useful evidence is a local M5 real-agent validation run against the
  direct-edit prompts. Use that evidence to decide whether existing task logs
  and `repo_task.status` are enough or whether a later richer task-status field
  is justified.

## 2026-05-07 (external-agent coding-task variants, initial fenced-prompt form)

### Changed

- Added explicit external-agent variants for the three bundled coding-task
  workloads: `patch-from-failure-external-agent`,
  `python-regression-fix-external-agent`, and
  `django-dashboard-regression-fix-external-agent`.
- Each variant copies the same fixture, prompt, and verifier as its
  fenced-patch source pack, but declares
  `harness = { id = "external-agent", timeout_s = 900 }` on the measured
  `repo-task` case.
- Added `scripts/benchpack-tmux-matrix --pack-set
  coding-tasks-external-agent`, expanding to those three variants with stable
  `*-external-agent` host-label suffixes. The existing default four-pack matrix
  and `--pack-set coding-tasks` fenced-patch expansion remain unchanged.
- Added `examples/external-agent/codex-oss-agent.py`, a local live-evidence
  wrapper that adapts the public external-agent context to
  `codex exec --oss --local-provider <provider>` for already-installed local
  providers such as Ollama.
- Updated the tmux helper launch path for the external-agent pack set to
  require `BENCHPACK_EXTERNAL_AGENT_ARGV` in the helper process environment and
  pass it into tmux windows without printing the value in dry-run output.
- Added focused pack and helper tests for the external-agent selection path and
  for preserving the existing fenced-patch coding-task behavior.

### Live Evidence

- Ran the M5-only `coding-tasks-external-agent` slice on 2026-05-07 with
  Codex CLI 0.128.0 in OSS/Ollama mode against `qwen3-coder:latest`.
  The public external-agent harness path, tmux environment injection, metadata,
  and model-call telemetry all worked, but all three verifiers still failed
  because the copied fenced-diff prompts caused the agent to emit diffs to
  stdout instead of editing the prepared workspaces. See `docs/run-log.md` for
  result directories and artifact policy.

### Open Questions

- The next useful evidence is an external-agent-specific task instruction path
  that asks the coding agent to edit the workspace directly, while preserving
  the existing fenced-patch default packs, result schema, and verifier
  semantics.

## 2026-05-07 (benchmark research backlog grooming)

### Changed

- Groomed `docs/implementation-plan.md` so the selected Gemma 4 E2B Q4_K_M
  strict-GGUF four-pack lane is no longer phrased as pending after completed
  M5, M4, and Hetzner evidence.
- Recorded that the first M5 Codex OSS/Ollama
  `coding-tasks-external-agent` run mechanically validated the public
  external-agent path, tmux environment injection, metadata, and model-call
  telemetry, but failed every deterministic verifier because copied
  fenced-diff prompts made the agent emit diffs to stdout instead of editing
  the workspace.
- Added `docs/benchmark-research.md` as a research backlog for stronger
  coding-agent benchmarks. It captures ProjDevBench-inspired project-level
  tasks, direct-edit external-agent variants, product classification/matching
  program tasks, resource-aware scoring, dataset validation, and scoring-design
  questions.
- Linked the research backlog from `README.md`.
- No live benchmarks were run, no datasets were downloaded, and no generated
  `results/*`, metadata, raw payloads, workspaces, task logs, model-call logs,
  secrets, or tokens were added.

### Open Questions

- What benchmark design should replace or complement the tiny fenced-patch
  repo-task packs for coding-agent comparison?
- Which direct-edit external-agent task should be implemented first so a real
  agent edits the prepared workspace while existing fenced-patch packs and
  verifier semantics remain unchanged?
- Which product classification or matching dataset can be used legally and
  reproducibly with small committed fixtures or an explicit external fetch
  step?
- Should resource-aware program evaluation report wall time and memory as
  separate metrics only, or define an explicit weighted score after the first
  prototype supplies evidence?

## 2026-05-07 (repo-task prompt contract tightening)

### Changed

- Tightened the bundled fenced-patch repo-task prompts for
  `patch-from-failure`, `python-regression-fix`, and
  `django-dashboard-regression-fix` after M5-only exploratory coding-task runs
  showed adapter success but deterministic verifier failure from missing,
  unapplicable, unfinished, or analysis-prefaced model patches.
- Added compact exact fixture context directly to those static prompt files:
  the editable source files, relevant test expectations, exact allowed
  repo-root paths, and the existing dashboard sorting helpers where useful.
- Strengthened the prompt-level output contract to require the entire response
  to be one complete fenced block whose info string is exactly `diff`, to start
  on the first line with the literal diff fence, to close the fence, to use
  exact repo-root paths, and to produce a `git apply`-applicable unified diff.
  The prompts now explicitly forbid `<think>`, hidden reasoning, analysis,
  explanations, shell commands, markdown outside the fence, `index` lines, and
  invented paths.
- Added focused prompt contract tests for the stricter format wording and
  embedded source/test anchors. Runner semantics, result schemas, adapter APIs,
  verifier behavior, pack manifests, tmux helper behavior, default matrices,
  and artifact policy remain unchanged.

### Open Questions

- Superseded by later same-day live evidence: the post-tightening M5
  `coding-tasks` runs completed mechanically through Ollama for Qwen3-Coder
  and Qwen3.6 dense, but all deterministic verifiers still failed. Do not
  rerun the same fenced-patch prompt set as the next useful slice.

## 2026-05-07 (tmux coding-task pack set)

### Changed

- Added an explicit `scripts/benchpack-tmux-matrix --pack-set coding-tasks`
  option for exploratory repo-task evidence. The named set expands to
  `patch-from-failure`, `python-regression-fix`, and
  `django-dashboard-regression-fix`, in that order.
- Kept the helper's no-argument default matrix unchanged:
  `smoke-chat`, `runtime-sweep`, `desktop-django-wrap`, and
  `patch-from-failure`.
- Positional custom packs continue to select an ad hoc matrix. The helper now
  rejects positional packs combined with `--pack-set` before printing dry-run
  commands or launching tmux, so operators do not accidentally run a mixed
  matrix.
- The new pack set remains a wrapper over existing `benchpack run` commands:
  metadata, endpoint, auth-env, stream-usage, `--force`, tmux sequencing, and
  launch-mode metadata-file checks keep the existing behavior. No runner
  semantics, result schemas, adapter APIs, pack manifests, verifier behavior,
  compare/report behavior, live benchmark workflow, or generated result
  artifact policy changed.

### Open Questions

- Superseded by later same-day live evidence: the M5 `coding-tasks` matrix
  launched and reached the adapter for all three packs, but deterministic
  verifiers failed across the set. The next useful direction is better
  benchmark design, not another generic fenced-patch run.

## 2026-05-07 (dashboard repo-task pack)

### Changed

- Added `django-dashboard-regression-fix` as a bundled measured `repo-task`
  pack over the existing fenced unified-diff contract. The pack has one
  `fix-dashboard-regressions` case, one stdlib-only repo fixture, no warmups,
  one measured repetition, non-streaming defaults, and deterministic
  `verify-script` scoring.
- The fixture is compact but multi-file and dashboard-shaped:
  `dashboard/permissions.py`, `dashboard/formatting.py`,
  `dashboard/views.py`, `dashboard/models.py`, and `tests/test_dashboard.py`.
  Intentional regressions cover unauthorized private/draft visibility,
  archived filtering, deterministic due/priority/title ordering, missing
  owner/status formatting, and input mutation.
- Added bundled-pack contract coverage, a fake-adapter CLI success path that
  confirms source fixture immutability plus workspace/patch/task/verify/
  `repo_task`/scoring fields, and a deterministic unpatched verifier failure
  check. No runner semantics, result schemas, adapter APIs, remote
  orchestration behavior, live benchmark workflows, or generated result
  artifacts changed.

### Open Questions

- Whether `django-dashboard-regression-fix` should join future default
  benchmark matrices remains an operator choice. It is a stronger bundled
  fenced-patch repo-task signal than `patch-from-failure`, but it is still not
  broad production external-agent proof.

## 2026-05-07 (Hetzner backlog sync)

### Changed

- Added `docs/gemma4-strict-gguf-trihost-summary.md`, a compact durable
  summary of the completed strict same-GGUF Gemma 4 E2B Q4_K_M four-pack
  evidence across M5, M4, and Hetzner. It records the exact artifact,
  result directories, outcome matrix, comparable runtime-sweep token/s table,
  Hetzner workload token/s rows, interpretation boundaries, production
  restoration boundary, and compact-artifact policy without committing
  generated result artifacts.

- Completed the missing Hetzner strict same-GGUF four-pack evidence for the
  selected Gemma 4 E2B Q4_K_M artifact. The remote checkout was clean at
  `65baa81`, then fast-forwarded from a local git bundle to `b1e62c0` because
  the remote's GitHub SSH origin was blocked by host-key verification. The
  remote tree was clean before running.
- Rechecked the live host before disruption: SSH worked; `llm`, `llm-mgmt`,
  and `caddy` were active/enabled; public `/healthz/` returned HTTP 200;
  public `/readyz/` returned `backend_available=true`; unauthenticated public
  `/v1/models` returned HTTP 401; TCP port 18011 had no listener; no matching
  `llama-server.*gemma4-e2b-q4km` process existed; and production GPU use was
  about 18,328 MiB at 38 C and 11.95 W.
- Created ignored remote metadata
  `metadata/hetzner-gemma4-llama-strict-gguf-20260507-161956-wrap-patch.json`
  and dry-ran `scripts/benchpack-tmux-matrix` for exactly
  `desktop-django-wrap` and `patch-from-failure` with `openai-chat`,
  `gemma4-e2b-q4km`, `http://127.0.0.1:18011/v1`, and no auth env var.
- Took a second short exclusive-GPU window by stopping only production
  `llm.service`, starting the same isolated CUDA `llama-server` command on
  `127.0.0.1:18011`, verifying local `/v1/models` returned one model, and
  running exactly one missing wrap pack and exactly one missing patch pack.
  `desktop-django-wrap` wrote
  `results/2026-05-07-hetzner-gex44-gemma4-llama-strict-gguf-20260507-161956-wrap`
  with two rows, both `ok=true`, and both regex cases passed.
  `patch-from-failure` wrote
  `results/2026-05-07-hetzner-gex44-gemma4-llama-strict-gguf-20260507-161956-patch`
  with one `fix-greeting` row, adapter `ok=true`, and deterministic
  `verify-script` scoring failed. The sampled verifier artifact showed
  `exit_code=1`; the task stderr summarized that the unified diff could not be
  applied cleanly and the workspace was left unchanged. This matches the Apple
  M4/M5 patch failure class and is model/task-quality evidence, not a serving
  or adapter failure.
- Pulled back only compact files from the two new Hetzner result directories:
  `run.jsonl`, `summary.md`, `hardware.json`, and `run-metadata.json`. Remote
  `raw/`, `patch/`, `task/`, and `verify/` artifacts stayed on Hetzner, and
  generated `results/*` artifacts remain ignored and uncommitted.
- Restored production after the two-pack slice. Final checks passed:
  `llm`, `llm-mgmt`, and `caddy` active/enabled; public `/healthz/` HTTP 200;
  public `/readyz/` with `backend_available=true`; unauthenticated public
  `/v1/models` HTTP 401; no listener on TCP port 18011; no matching
  `llama-server.*gemma4-e2b-q4km` process; and GPU memory back to about
  18,328 MiB used.
- Generated a read-only `benchpack report` across the strict-GGUF tri-host
  four-pack set. The report warns when mixed pack IDs are compared together,
  so performance claims stay limited to the matching `runtime-sweep` compare.
  Wrap and patch are recorded as scoring outcomes only.

- Ran the next narrow Hetzner strict same-GGUF benchmark slice for the selected
  Gemma 4 E2B Q4_K_M artifact. The remote `/Users/jochen/projects/llm-benchpacks`
  checkout did not already exist, so it was created from the clean local
  `65baa81` commit; the remote tree was verified clean before running.
- Took a short exclusive-GPU window by stopping production `llm.service`,
  starting the isolated CUDA
  `/opt/llm/lnb011-llama-cpp-a09a00e50/build-cuda/bin/llama-server`
  `9030 (a09a00e50)` on `127.0.0.1:18011`, and serving the same
  `bartowski/google_gemma-4-E2B-it-GGUF` file
  `google_gemma-4-E2B-it-Q4_K_M.gguf` with SHA-256
  `b5310340b3a23d31655d7119d100d5df1b2d8ee17b3ca8b0a23ad7e9eb5fa705`,
  alias `gemma4-e2b-q4km`, 8K context, f16 KV caches, prompt cache, and
  `--reasoning off`.
- Exactly one remote-local `smoke-chat` run passed against
  `http://127.0.0.1:18011/v1`, writing
  `results/2026-05-07-hetzner-gex44-gemma4-llama-strict-gguf-20260507-154814-smoke`
  with one `capital` row, `ok=true`, and deterministic `contains` scoring
  passed. Because smoke passed, exactly one `runtime-sweep` followed and wrote
  `results/2026-05-07-hetzner-gex44-gemma4-llama-strict-gguf-20260507-154814-runtime`
  with 9 measured rows, all `ok=true`, pack scoring mode `none` represented by
  no row scoring object, no warmup rows in `run.jsonl`, and TTFT, prefill TPS,
  decode TPS, total TPS, prompt tokens, cached-prompt tokens, and output tokens
  populated.
- Sampled remote raw artifacts and the `llama-server` log showed no observed
  `reasoning_content`, template/tool/EOG leakage, or truncation markers. Raw
  payload directories stayed on the Hetzner host. Only compact `run.jsonl`,
  `summary.md`, `hardware.json`, and `run-metadata.json` files were pulled back
  locally, and generated `results/*` artifacts remain ignored and uncommitted.
- The strict-GGUF tri-host runtime-sweep compare over the existing Apple
  current-commit M5/M4 runtime directories and the new Hetzner runtime
  directory reported `prefill parity=comparable` for short, medium, and long.
  Median total TPS M5 vs M4 vs Hetzner was 158.45 vs 137.19 vs 118.49 short,
  159.73 vs 137.83 vs 117.50 medium, and 161.02 vs 138.63 vs 117.33 long.
  Median decode TPS was 164.00 vs 142.55 vs 122.14 short, 163.63 vs 141.75 vs
  120.58 medium, and 163.90 vs 141.02 vs 119.38 long.
- Production was restored after the slice. `llm`, `llm-mgmt`, and `caddy` were
  active/enabled; public `/healthz/` returned HTTP 200; public `/readyz/`
  returned `backend_available=true`; unauthenticated public `/v1/models`
  returned HTTP 401; TCP port 18011 had no listener; no matching
  `llama-server.*gemma4-e2b-q4km` process remained; and GPU memory returned to
  the production baseline of about 18,328 MiB used.

- Recorded the sibling LNB-011 outcome: the Hetzner host now has an isolated
  CUDA `llama-server` build at llama.cpp `9030 (a09a00e50)`, the same
  `bartowski/google_gemma-4-E2B-it-GGUF` Q4_K_M artifact with SHA-256
  `b5310340b3a23d31655d7119d100d5df1b2d8ee17b3ca8b0a23ad7e9eb5fa705`, and a
  successful local-only CUDA `/v1/models` load with 36/36 layers offloaded.
  Production vLLM was restored afterward. No Hetzner benchmark pack,
  runtime-sweep, matrix, generation, public request, or quality evaluation was
  run.
- Rechecked the live host after LNB-011. `llm`, `llm-mgmt`, and `caddy` were
  active/enabled; public `/healthz/` was healthy; public `/readyz/` reported
  `backend_available=true`; unauthenticated public `/v1/models` returned
  HTTP 401; and no listener remained on TCP port 18011. No token value,
  authenticated request, benchmark pack, generation, model switch, deploy, or
  secret change was made.

- Recorded the sibling LNB-010 outcome: benchmark-scoped authenticated public
  Hetzner `/v1` access was provisioned, authenticated `/v1/models` returned one
  model, and exactly one `smoke-chat` run passed through
  `https://llm.django-cast.com/v1` with
  `--openai-api-key-env BENCHPACK_HETZNER_OPENAI_TOKEN`. No token values,
  benchmark matrix, load test, generated result artifact commit, or raw model
  output were added to this repo.

- Synced `llm-benchpacks` forward-looking Gemma 4 planning docs with the
  sibling `llm-node-bare` backlog after LNB-008 and LNB-009 landed there.
- Updated the model target catalog, implementation plan, and tri-host runbook
  to stop treating Hetzner GPU-driver recovery, Qwen2.5 baseline restoration,
  Gemma-4-capable vLLM role support, and the vLLM E2B full-card idle-load
  preflight as current blockers.
- Preserved the comparison boundary: the proven Hetzner service route is
  vLLM with Hugging Face BF16 weights, while sibling LNB-011 separately proves
  strict same-GGUF `llama-server` load readiness. Neither path has produced a
  Hetzner Gemma 4 benchmark row yet.

### Open Questions

- Authenticated public `/v1` smoke is complete for the Qwen2.5 production vLLM
  lane. It remains separate from Gemma 4 service-shaped vLLM evidence and from
  the strict same-GGUF local-only `llama-server` lane.
- Hetzner strict same-GGUF `smoke-chat`, `runtime-sweep`,
  `desktop-django-wrap`, and `patch-from-failure` have now all run for the
  selected Gemma 4 E2B Q4_K_M artifact. The strict-GGUF tri-host four-pack
  evidence is complete enough to summarize, with patch verifier failure
  consistent across M5, M4, and Hetzner.

## 2026-05-07 (External-agent model-call summaries)

### Changed

- Added safe summary parsing for optional public `external-agent`
  `task/<case-id>/rep-NNN.model-calls.jsonl` artifacts. The runner still does
  not require or pre-create those files and does not add paths or payloads to
  `run.jsonl`.
- `summary.md` and `benchpack report` now render aggregate model-call
  telemetry when optional logs exist: call counts, valid/invalid counts,
  ok/failed/error counts, unique model/adapter/endpoint labels, summed
  duration, and summed token fields.
- The parser accepts only the recommended allowlisted safe fields and counts
  malformed or unsafe lines as invalid without echoing their payloads, so full
  prompts, full responses, request bodies, headers, credentials, and arbitrary
  harness keys stay out of summaries and reports.

### Open Questions

- Full production external coding-agent execution, required model-call
  logging beyond the optional summary artifact, richer harness configuration,
  and richer task status/reporting remain later Phase 3 work.

## 2026-05-07 (Gemma 4 Apple strict-GGUF four-pack)

### Changed

- Ran fresh same-commit (`2acd1b3`) Gemma 4 strict-GGUF four-pack matrices on
  both the local M5 Max and remote M4 Max Studio after updating ignored
  host-local metadata to record that commit. Both hosts used the same pinned
  `bartowski/google_gemma-4-E2B-it-GGUF` Q4_K_M artifact, SHA-256
  `b5310340b3a23d31655d7119d100d5df1b2d8ee17b3ca8b0a23ad7e9eb5fa705`,
  `/opt/homebrew/bin/llama-server` version `9030 (a09a00e50)`,
  `gemma4-e2b-q4km`, `--reasoning off`, and matching context/cache/batch
  options.
- The current-commit M5 matrix wrote
  `results/2026-05-07-m5-max-gemma4-llama-reasoning-off-4pack-20260507-1112-*`.
  The current-commit M4 matrix wrote and pulled back compact artifacts under
  `results/2026-05-07-m4-max-gemma4-llama-reasoning-off-4pack-20260507-1116-*`.
  Only `run.jsonl`, `summary.md`, `hardware.json`, and `run-metadata.json`
  were pulled back from the M4; remote raw/workspace/patch/task/verify payloads
  stayed on the M4 Studio and generated results remain ignored.
- For both current-commit matrices, `smoke-chat` passed, `runtime-sweep` wrote
  9/9 `ok=true` unscored rows, both `desktop-django-wrap` rows passed regex
  scoring, and `patch-from-failure` reached the endpoint but failed
  deterministic `verify-script` scoring. The tiny repo-task verifier failure is
  therefore consistent across M5 and M4 for this artifact.
- `benchpack compare` over the current-commit runtime-sweep directories showed
  `prefill parity=comparable` for short, medium, and long. Median total TPS
  M5 vs M4 was 158.45 vs 137.19 short, 159.73 vs 137.83 medium, and 161.02 vs
  138.63 long. Median decode TPS M5 vs M4 was 164.00 vs 142.55 short, 163.63
  vs 141.75 medium, and 163.90 vs 141.02 long.
- Stopped the local M5 and remote M4 `llama-server` sessions after the matrices
  and confirmed no listener on TCP port 8081 and no matching
  `llama-server.*gemma4-e2b-q4km` process.

### Open Questions

- Apple-lane Gemma 4 strict-GGUF M4/M5 four-pack parity is now complete for
  the selected E2B Q4_K_M artifact and `llama-server --reasoning off`.
- The `patch-from-failure` verifier failure remains a consistent tiny
  repo-task model/task-quality signal on both Apple hosts, not a serving or
  adapter blocker.
- Hetzner remains separate from this Apple strict-GGUF result. The later
  Hetzner backlog sync entry above supersedes the deployment-side recovery and
  vLLM full-card preflight blockers; strict same-GGUF llama.cpp parity and
  authenticated benchmark access remain separate.

## 2026-05-07 (Gemma 4 M4 strict-GGUF preflight)

### Changed

- Preserved the dirty M4 Studio `/Users/jochen/projects/llm-benchpacks`
  working tree in git stash `pre-gemma4-m4-sync-20260507`, then fast-forwarded
  the M4 repo to `a82fb3f` (`Record Gemma 4 M5 four-pack matrix`) so the M4
  preflight used the same source commit as the local M5 checkpoint.
- Downloaded the same pinned
  `bartowski/google_gemma-4-E2B-it-GGUF` revision
  `b5e99bd964eaacc27ba484bb2eb3e9f6160b9143`, file
  `google_gemma-4-E2B-it-Q4_K_M.gguf`, on the M4 Studio and verified SHA-256
  `b5310340b3a23d31655d7119d100d5df1b2d8ee17b3ca8b0a23ad7e9eb5fa705`.
- Started M4 `/opt/homebrew/bin/llama-server` version `9030 (a09a00e50)` on
  `127.0.0.1:8081` only, with alias `gemma4-e2b-q4km`, the same
  context/cache/batch settings as M5, and `--reasoning off`. The server loaded
  successfully, offloaded 36/36 layers to Metal, logged `thinking = 0`, and
  exposed the alias through `/v1/models`.
- Ran exactly one M4 `benchpack run smoke-chat --adapter openai-chat`. It
  passed with `ok=true`, `scoring.passed=true`, `finish_reason=stop`, normal
  content `The capital of France is Paris.`, no `reasoning_content`, no
  visible template/tool/EOG leakage, and prompt/output/cached tokens 21/8/0.
- Because smoke passed, ran exactly one M4 `benchpack run runtime-sweep
  --adapter openai-chat`. It wrote 9 measured rows, all `ok=true`, scoring mode
  `none`, with warmup artifacts excluded from `run.jsonl`. Streaming usage was
  accepted, TTFT and usage-derived timing/token fields were present, sampled
  responses had normal content with no observed `reasoning_content` or
  template/tool/EOG leakage, and server logs showed `truncated = 0` for the
  measured requests. Median total TPS by case was 135.58 short, 136.38 medium,
  and 138.35 long; median TTFT was 24.5 ms, 25.8 ms, and 13.9 ms respectively.
- Stopped the M4 server after the runtime-sweep and confirmed no listener on
  TCP port 8081 and no matching `llama-server.*gemma4-e2b-q4km` process.
  Pulled back only compact smoke/runtime artifacts (`run.jsonl`, `summary.md`,
  `hardware.json`, and `run-metadata.json`) plus ignored
  `metadata/m4-gemma4-llama-server.json`; remote `raw/` payloads stayed on the
  M4 Studio and generated results remain ignored.

### Open Questions

- M4 checksum/load/smoke/runtime-sweep now pass for the selected strict-GGUF
  `llama-server --reasoning off` configuration, so an M4 four-pack matrix is
  the next Apple-lane step if the campaign wants parity with the local M5
  matrix.
- The local M5 `patch-from-failure` verifier failure remains a
  model/task-quality blocker for the tiny repo-task pack, not a serving or
  adapter blocker.
- Hetzner remains separate and blocked by deployment-side GPU-driver/service
  recovery, exclusive-GPU full-card Gemma 4 serving preflight, same-GGUF
  llama.cpp parity, and authenticated benchmark access.

## 2026-05-07 (Hetzner Gemma 4 progress recheck)

### Changed

- Rechecked the sibling `llm-node-bare` repo and the live
  `root@llm.django-cast.com` host with read-only SSH commands. The host is
  reachable, `llm`, `llm-mgmt`, and `caddy` are active/enabled, the resident
  Qwen2.5 still serves locally, management `/healthz/` and `/readyz/` return
  HTTP 200, and public unauthenticated `/v1/models` returns HTTP 401.
- Confirmed the live GPU inventory: NVIDIA RTX 4000 SFF Ada Generation,
  20,475 MiB VRAM, driver 580.126.09, with the resident Qwen2.5 service using
  about 16.1 GiB VRAM and about 3.9 GiB free at recheck time.
- Confirmed sibling deployment progress: an isolated
  `/opt/llm/lnb007-gemma4-vllm-cu129` runtime imports Gemma 4 support with
  vLLM 0.20.1, Transformers 5.8.0, Torch 2.11.0+cu129, and CUDA 12.9; the
  pinned `google/gemma-4-E2B-it` snapshot is cached under the isolated cache
  layout. Updated backlog/readiness docs to make the next Hetzner item an
  exclusive-GPU full-card E2B load preflight, not a benchmark run.
- A later same-day post-`apt dist-upgrade` health gate in the sibling repo
  blocked that preflight before any Gemma 4 process was launched: `nvidia-smi`
  fails with `Failed to initialize NVML: Driver/library version mismatch`,
  `llm.service` is stuck in `activating (auto-restart)`, local Qwen2.5
  `/v1/models` is down, management `/readyz/` reports
  `backend_available: false`, and public unauthenticated `/v1/models` still
  returns HTTP 401.

### Open Questions

- Hetzner Gemma 4 serving readiness first needs operator-approved GPU-driver
  recovery and a healthy Qwen2.5 baseline again. Only then should LNB-008 stop
  the current `llm` service for an exclusive-GPU full-card preflight with
  temporary local-only vLLM on `127.0.0.1:18007`.
- Superseded by the 2026-05-07 Hetzner backlog sync entry above: GPU-driver
  recovery, Qwen2.5 baseline restoration, and the LNB-008 full-card vLLM E2B
  idle-load preflight have since landed in the sibling deployment repo.
- The sibling LNB-005 contract later landed the authenticated benchmark access
  procedure; live token provisioning and authenticated smoke execution remain
  later operator actions.
- Local M5 `runtime-sweep` remained an independent gate at the time of this
  Hetzner recheck; the follow-up same-day local M5 entry below records that
  result. M4 checksum/load/smoke and Hetzner full-card serving preflight were
  independent gates at the time of this entry and are superseded by the later
  same-day Apple and Hetzner backlog-sync entries above.

## 2026-05-07 (Gemma 4 local M5 runtime-sweep with reasoning off)

### Changed

- Ran exactly one local M5 `benchpack run runtime-sweep` against
  `gemma4-e2b-q4km` on `http://127.0.0.1:8081/v1`, using the selected
  strict same-GGUF `llama-server` command with `--reasoning off` and ignored
  `metadata/m5-gemma4-llama-server.json`.
- The run completed successfully with 9 measured rows, matching the expected
  3 cases x 3 repetitions. Warmup requests produced raw artifacts but no
  measured rows, all measured rows had `ok=true`, scoring was `none`, TTFT and
  usage-derived token/timing fields were present, and
  `stream_options.include_usage=true` was accepted.
- Sampled raw responses contained normal assistant content, no observed
  `reasoning_content`, and no visible template, tool, or EOG leakage. The
  stored streaming response aggregate does not expose `finish_reason`, but the
  server logs showed HTTP 200 requests ending with `truncated=0` rather than a
  length-stop pattern.
- Recorded the compact result in ignored local metadata and left
  `results/2026-05-07-m5-max-gemma4-llama-reasoning-off-runtime/` ignored and
  uncommitted. No four-pack matrix, M4 work, Hetzner work, SSH command,
  sibling-repo work, non-loopback endpoint call, or additional runtime was
  performed.

### Open Questions

- The tested local M5 strict-GGUF `llama-server --reasoning off`
  configuration supported proceeding to a local M5 four-pack matrix through the
  normal metadata/tmux dry-run workflow; the follow-up same-day entry below
  records that matrix result.
- Superseded by later same-day entries: M4 strict-GGUF smoke/runtime and
  same-commit four-pack evidence landed, and the Hetzner strict-GGUF lane later
  completed smoke/runtime plus wrap/patch for the selected artifact.

## 2026-05-07 (Gemma 4 local M5 four-pack matrix)

### Changed

- Started the selected local M5 `gemma4-e2b-q4km` GGUF through
  `/opt/homebrew/bin/llama-server` on `127.0.0.1:8081` with the validated
  `--reasoning off` command, rendered the default four-pack tmux dry run, and
  launched exactly one local M5 matrix for `smoke-chat`, `runtime-sweep`,
  `desktop-django-wrap`, and `patch-from-failure`.
- All four `benchpack run` commands exited 0 and wrote ignored result
  directories under
  `results/2026-05-07-m5-max-gemma4-llama-reasoning-off-4pack-20260507-1012-*`.
  `smoke-chat` passed `contains`, `runtime-sweep` wrote 9/9 `ok=true`
  unscored rows, and both `desktop-django-wrap` rows passed regex scoring.
- `patch-from-failure` reached the endpoint and wrote one `ok=true` row, but
  `verify-script` scoring failed. The model returned a fenced diff, but it
  targeted a class-based `greeter.py` shape that did not match the fixture;
  `git apply --check` rejected the patch, the workspace stayed unchanged, and
  the verifier saw `Hello Ada.` instead of `Hello, Ada!`.
- Recorded the compact matrix result in ignored local metadata, stopped the
  server, and removed the tmux session. No M4 work, Hetzner work, SSH command,
  sibling-repo work, endpoint outside loopback, second runtime, or generated
  result curation was performed.

### Open Questions

- The selected local M5 strict-GGUF `llama-server --reasoning off`
  configuration is runtime-ready for the four-pack workflow, but the tiny
  repo-task pack is a local model/task-quality blocker for this artifact.
- Decide whether the `patch-from-failure` failure is acceptable signal for the
  campaign, should be retried under the same strict local M5 setup, or should
  be compared against M4 after strict-GGUF M4 preflight.
- Superseded by later same-day entries: the Apple same-commit four-pack and the
  Hetzner strict-GGUF completion slices landed. The current blocker is
  benchmark quality for coding-agent tasks, not M4 or Hetzner strict-GGUF
  readiness for the selected four-pack lane.

## 2026-05-06 (Gemma 4 local M5 smoke-chat with reasoning off)

### Changed

- Retried exactly one local M5 `benchpack run smoke-chat` against
  `gemma4-e2b-q4km` on `http://127.0.0.1:8081/v1`, with the selected
  `llama-server` GGUF command plus `--reasoning off` and ignored
  `metadata/m5-gemma4-llama-server.json`.
- The measured row passed: `ok=true`, `scoring.passed=true`,
  `finish_reason=stop`, normal assistant content
  `The capital of France is Paris.`, no `reasoning_content`, and token counts
  of 21 prompt, 8 output, and 0 cached prompt tokens.
- Recorded the compact result in ignored local metadata and left the generated
  `results/2026-05-06-m5-max-gemma4-llama-reasoning-off-smoke-20260506-2124/`
  directory ignored and uncommitted. No `runtime-sweep`, benchmark matrix, M4
  work, Hetzner work, SSH command, sibling-repo work, or non-loopback endpoint
  call was performed.

### Open Questions

- The local M5 smoke-chat scoring blocker is resolved for the selected strict
  same-GGUF candidate when `llama-server` is started with `--reasoning off`.
- A local M5 `runtime-sweep` remains a separate explicit next slice; do not
  infer four-pack matrix readiness from this single-pack smoke.
- M4 and Hetzner strict same-GGUF checksum parity, `llama-server` support,
  comparable runtime options, memory fit, token provisioning, SSH/inventory,
  and serving readiness remain unresolved.

## 2026-05-06 (Gemma 4 local M5 thinking-control smoke)

### Changed

- Started the selected local M5 `gemma4-e2b-q4km` GGUF through
  `/opt/homebrew/bin/llama-server` on loopback with the previous conservative
  context/cache/batch settings plus exactly one thinking-control override:
  `--reasoning off`.
- `llama-server` loaded successfully and logged `thinking = 0` for the Gemma 4
  chat template. A single direct non-streaming `/v1/chat/completions` request
  using the bundled `smoke-chat` France prompt, `temperature=0`,
  `max_tokens=64`, and `stream=false` returned HTTP 200, valid JSON, normal
  assistant content `The capital of France is Paris.`, no
  `reasoning_content`, and `finish_reason=stop`.
- Recorded the compact direct-smoke observation in ignored
  `metadata/m5-gemma4-llama-server.json`, stopped the server, and deliberately
  did not run `benchpack run`, `runtime-sweep`, a benchmark matrix, M4 work,
  Hetzner work, SSH commands, or non-loopback endpoint calls.

### Open Questions

- A future local M5 `benchpack run smoke-chat` retry should use the same
  `llama-server` command with `--reasoning off` before launching
  `runtime-sweep` or the four-pack matrix.
- `--reasoning-budget 0` remains untested in this slice because
  `--reasoning off` resolved the direct 64-token smoke behavior.
- M4 and Hetzner strict same-GGUF checksum parity, `llama-server` support,
  comparable runtime options, memory fit, token provisioning, SSH/inventory,
  and serving readiness remain unresolved.

## 2026-05-06 (Gemma 4 local M5 benchpack smoke-chat)

### Changed

- Ran exactly one local M5 `benchpack run smoke-chat` against the selected
  `gemma4-e2b-q4km` alias on `http://127.0.0.1:8081/v1`, with
  `--run-metadata metadata/m5-gemma4-llama-server.json`.
- The `openai-chat` adapter reached the local `llama-server` endpoint and
  wrote one measured row with `ok=true`, but bundled `smoke-chat` scoring
  failed because the response spent the full `max_tokens=64` completion budget
  on `reasoning_content`, returned empty normal assistant content, and did not
  contain `Paris`.
- Recorded the compact smoke result in ignored local metadata and left the
  generated `results/2026-05-06-m5-max-gemma4-llama-20260506-2044-smoke/`
  directory ignored and uncommitted. The server was stopped after the run. No
  benchmark matrix, M4 work, Hetzner work, SSH command, sibling-repo work, or
  non-loopback endpoint call was performed.

### Open Questions

- Gemma 4 thinking behavior needs a deliberate serving, prompt, adapter, or
  token-budget strategy before running `runtime-sweep` or the four-pack matrix
  with this local `llama-server` configuration.
- Local `llama-server --help` exposes untested candidate controls such as
  `--reasoning off`, `--reasoning-budget 0`, `--chat-template-kwargs`, and
  `--reasoning-format`; a future narrow slice should validate one of those
  before retrying benchmark packs.
- M4 and Hetzner strict same-GGUF checksum parity, `llama-server` support,
  comparable runtime options, memory fit, token provisioning, SSH/inventory,
  and serving readiness remain unresolved.

## 2026-05-06 (Gemma 4 local M5 chat-completions smoke)

### Changed

- Started the already-selected local M5
  `bartowski/google_gemma-4-E2B-it-GGUF` E2B Q4_K_M artifact through
  `/opt/homebrew/bin/llama-server` on loopback with alias
  `gemma4-e2b-q4km` and the previously captured conservative context/cache/
  batch settings.
- Sent one direct non-streaming `/v1/chat/completions` request to
  `http://127.0.0.1:8081/v1` without running `benchpack run`; the endpoint
  returned HTTP 200, valid chat-completion JSON, and exact
  `GEMMA4_SMOKE_OK` content without visible template, tool, thinking, or EOG
  leakage.
- Sent one tiny streaming compatibility request with
  `stream_options.include_usage=true`; the endpoint accepted it and returned a
  final usage chunk, so future `openai-chat` runs can keep the default
  `--openai-stream-usage include` for this local server.
- Recorded the direct smoke observations in ignored
  `metadata/m5-gemma4-llama-server.json`. No `benchpack run`, benchmark
  matrix, M4 work, Hetzner work, SSH command, endpoint call outside local
  loopback, or generated `results/*` artifact was produced.

### Open Questions

- The tiny streaming request emitted only `reasoning_content` chunks before
  `finish_reason=length`, so Gemma 4 thinking behavior may consume an entire
  very small streaming token budget before any normal content is emitted, even
  though include-usage compatibility is confirmed.
- M4 and Hetzner strict same-GGUF checksum parity, `llama-server` support,
  comparable runtime options, memory fit, token provisioning, SSH/inventory,
  and serving readiness remain unresolved.
- A full `benchpack run smoke-chat` and any four-pack matrix still require
  explicit authorization.

## 2026-05-06 (Gemma 4 local M5 GGUF preflight)

### Changed

- Downloaded exactly the first strict same-GGUF candidate,
  `bartowski/google_gemma-4-E2B-it-GGUF` revision
  `b5e99bd964eaacc27ba484bb2eb3e9f6160b9143`, file
  `google_gemma-4-E2B-it-Q4_K_M.gguf`, to the local Hugging Face cache for M5
  preflight.
- Captured local SHA-256
  `b5310340b3a23d31655d7119d100d5df1b2d8ee17b3ca8b0a23ad7e9eb5fa705` and
  recorded it in ignored metadata.
- Verified that local `/opt/homebrew/bin/llama-server` version
  `9030 (a09a00e50)` can load the selected GGUF on loopback with alias
  `gemma4-e2b-q4km`, `--ctx-size 8192`, `--batch-size 1024`,
  `--ubatch-size 512`, f16 KV cache types, `--gpu-layers auto`, and
  `--parallel 1`.
- Recorded load behavior, tokenizer/chat-template observations, and local idle
  memory notes in `metadata/m5-gemma4-llama-server.json`, which remains ignored
  and local by default.
- Ran only the `scripts/benchpack-tmux-matrix --dry-run` render for the local
  M5 Gemma 4 alias. No benchmark matrix, `benchpack run`, M4 work, Hetzner
  work, SSH commands, endpoint calls, or generated `results/*` artifacts were
  produced.
- Updated `docs/gemma4-tri-host-runbook.md` with the durable M5 preflight
  status while keeping M4 and Hetzner checksum/load/memory-fit blockers open.
- Updated `docs/implementation-plan.md` so the Gemma 4 operational track now
  records the local M5 first-candidate preflight as landed while leaving
  chat-completion smoke, M4/Hetzner parity, token provisioning, SSH/inventory,
  and serving readiness open.

### Open Questions

- Chat-completion output formatting remains unresolved until a single smoke
  call is explicitly authorized; the preflight used only load logs and
  `/v1/models`.
- M4 and Hetzner strict same-GGUF checksum parity, `llama-server` support,
  comparable runtime options, and memory fit remain unverified.
- Hetzner token provisioning, SSH/inventory, serving readiness, and checksums
  for alternative Gemma 4 artifacts remain separate follow-ups.

## 2026-05-06 (Gemma 4 artifact verification and catalog table)

### Changed

- Updated `docs/model-targets.md` with a verified Gemma 4 artifact table based
  on current primary sources: Google announcement/model pages, Hugging Face
  model and repo metadata, Transformers Gemma4 docs, vLLM supported-models and
  Gemma 4 recipe docs, ggml-org/bartowski/Unsloth GGUF repos, official Ollama
  tags, and mlx-community MLX conversion repos.
- Resolved the previous placeholder IDs as real public Hugging Face repos:
  `google/gemma-4-E2B-it` and `google/gemma-4-E4B-it`, with Apache 2.0 license
  metadata, non-gated HF API state, and immutable repo revision guidance.
- Recorded exact small-target GGUF and MLX artifact candidates, including the
  first strict same-GGUF dry-run candidate
  `bartowski/google_gemma-4-E2B-it-GGUF` file
  `google_gemma-4-E2B-it-Q4_K_M.gguf`, plus upstream ggml-org and Unsloth
  alternatives, official Ollama Q4_K_M tags, and MLX Community 4-bit
  conversions.
- Aligned `docs/gemma4-tri-host-runbook.md` with the verified catalog while
  keeping endpoint values, hostnames, checksums, runtime versions, context/cache
  options, memory fit, and live run status as placeholders.
- Marked the catalog/runbook artifact verification slice as landed in
  `docs/implementation-plan.md`. No live benchmarks, endpoint calls, SSH
  commands, model downloads, or generated `results/*` artifacts were produced.

### Open Questions

- Post-download checksums, exact local `llama-server`/Ollama/MLX/vLLM load
  behavior, tokenizer/chat-template behavior through each server, and memory fit
  still need preflight validation before launch.
- Hetzner token provisioning, live SSH/inventory verification, and serving
  readiness remain operational blockers tracked outside this repo slice.

## 2026-05-06 (Gemma 4 tri-host runbook and comparison mode)

### Changed

- Added `docs/gemma4-tri-host-runbook.md` for M4, M5, and Hetzner Gemma 4
  campaign planning without running live benchmarks.
- Selected strict same-GGUF parity through `llama-server` on all three hosts as
  the primary first campaign mode, subject to artifact, runtime, and memory-fit
  validation.
- Documented the secondary service-shaped Apple-vs-Hetzner path as
  runtime-and-format evidence, not strict artifact parity.
- Added placeholder-only metadata examples for M5, M4, Hetzner
  `llama-server`, and optional Hetzner vLLM, including runtime command,
  artifact, quantization, checksum, endpoint, auth env var name, context/cache,
  power, thermal, background load, and comparison mode fields.
- Extended `scripts/benchpack-tmux-matrix` with
  `--openai-api-key-env <ENV_NAME>` as a dry-run/testable pass-through to
  generated `benchpack run` commands. The helper does not read token values.
- Updated the README, Apple Silicon runbook, model target catalog,
  implementation plan, and architecture helper boundary notes. No live
  benchmarks were run and no generated `results/*` artifacts were produced.

### Open Questions

- Exact Gemma 4 artifact IDs, revisions, quantization filenames, checksums,
  license gates, MLX/GGUF/vLLM support, and memory fit still need validation.
- Hetzner token provisioning, SSH/inventory verification, and Gemma 4 serving
  readiness remain operational blockers before any live tri-host campaign.

## 2026-05-06 (authenticated openai-chat endpoints)

### Changed

- Added explicit `benchpack run --openai-api-key-env <ENV_NAME>` support for
  `openai-chat` so authenticated OpenAI-compatible endpoints can receive
  `Authorization: Bearer <token>` headers.
- The token is read only from the named environment variable when that option
  is supplied. Unauthenticated local endpoint behavior remains the default, and
  the runner does not implicitly read `OPENAI_API_KEY`.
- Preserved the existing result row shape, raw request/response body artifacts,
  `--openai-stream-usage include|omit` behavior, compare/report behavior, and
  manifest syntax. Raw request files remain JSON request bodies only and do not
  include HTTP headers.
- External-agent context and adapter defaults may contain the configured
  environment variable name, but never the resolved bearer token value. Missing
  or empty configured env vars fail deterministically without logging a token.
- No live benchmarks were run and no generated `results/*` artifacts were
  produced.

### Open Questions

- Hetzner token provisioning, live SSH/inventory verification, and Gemma 4
  serving readiness remain operational prerequisites before the next live
  tri-host benchmark campaign.

## 2026-05-06 (external-agent process-tree timeout cleanup)

### Changed

- Replaced direct timeout handling for runner-owned external subprocess
  harnesses with POSIX process-group cleanup: external agents start in a new
  process group/session, timeout handling sends a bounded terminate signal, and
  escalates to kill when processes do not exit.
- Preserved existing external-agent task logs, deterministic timeout stderr
  text, patch capture, verifier ordering, direct executor rejection of
  `harness_id="external-agent"`, public CLI argv/context behavior, and
  `run.jsonl` row shape.
- Added executor coverage proving a child process that ignores `SIGTERM` does
  not survive an external harness timeout and that pre-timeout workspace
  mutation still reaches patch capture.

### Open Questions

- Richer task status/reporting, named harness artifacts, required model-call
  logging, task environments, and production coding-agent integration remain
  separate future slices.

## 2026-05-06 (model target catalog and Gemma 4 tri-host planning)

### Changed

- Added `docs/model-targets.md` as the source-controlled catalog for current
  preferred model targets, artifact-parity notes, and revisit cadence.
- Recorded Gemma 4 as the preferred current small-model planning target for a
  future M4/M5/Hetzner slice, while retaining Qwen3.6 as the continuity target
  for explicit Qwen M4/M5 comparisons and existing curated results.
- Added backlog items in the implementation plan for authenticated
  OpenAI-compatible endpoint support, Gemma 4 tri-host runbook work, parity
  mode selection, runtime/artifact validation, and live Hetzner inventory
  verification through the sibling deployment repo.
- Coordinated with the sibling `llm-node-bare` planning shift to a Markdown
  backlog in that repo's `docs/backlog.md`, including LiteLLM removal or
  justification as deployment-side work.
- No live benchmarks were run and no generated `results/*` artifacts were
  produced.

### Open Questions

- Exact Gemma 4 artifacts, revisions, quantizations, MLX/GGUF/Ollama/vLLM
  support, license gates, and memory fit still need validation before launch.
- The first Gemma 4 tri-host comparison still needs an explicit choice between
  strict same-GGUF parity and an operational runtime-and-format comparison.
- The public Hetzner endpoint currently requires authentication, and
  `openai-chat` still needs a safe Authorization header path before it can be
  used directly.

## 2026-05-06 (external-agent deterministic model-call example)

### Changed

- Added `examples/external-agent/model-call-agent.py` as a deterministic,
  offline, production-shaped external-agent example that reads the public
  context, performs one stdlib HTTP JSON request to an example-owned local fake
  endpoint, mutates only the prepared workspace from the deterministic
  response, and writes one safe model-call JSONL line to
  `run.model_call_log_path`.
- Added focused CLI coverage that runs the source-controlled example through
  `BENCHPACK_EXTERNAL_AGENT_ARGV`, verifies the normal adapter call still
  happens before the external task phase, proves the local fake endpoint sees
  exactly one tiny safe request, and preserves patch capture, verifier
  execution, source fixture immutability, and existing result row shape.
- Updated example and project docs to make both external-agent examples
  discoverable while keeping the model-call log optional, harness-owned, and
  opaque to the runner. No runner parsing, validation, summaries, reports,
  `run.jsonl` fields, adapter raw artifacts for harness-owned calls, manifest
  command syntax, task environments, or live benchmark artifacts were added.
- Review follow-up tightened `model-call-agent.py` so `--model-call-url` must
  point at a plain HTTP loopback host and must not contain credentials or query
  strings.

### Open Questions

- Real production harnesses may still prove a need for enforced model-call
  telemetry schema, richer task status, named harness artifacts, or
  process-tree cleanup policy in later slices.

## 2026-05-06 (external-agent reference harness example)

### Changed

- Added `examples/external-agent/reference-agent.py` as a deterministic local
  reference harness for the public `external-agent` subprocess and context
  handoff.
- The example validates core context fields against the appended argv, mutates
  only the prepared workspace by writing a small marker file, and writes one
  recommended model-call JSONL line to `run.model_call_log_path` without making
  live model calls.
- Added example usage documentation and focused CLI coverage that runs the
  source-controlled example through `BENCHPACK_EXTERNAL_AGENT_ARGV`, preserving
  adapter-before-task ordering, patch capture, verifier execution, and the
  existing result row shape.
- Kept the model-call log optional, harness-owned, and opaque to the runner:
  no parsing, validation, summaries, reports, `run.jsonl` fields, adapter
  schema changes, normal `raw/` artifacts, manifest command syntax, task
  environments, or production agent integration were added.

### Open Questions

- Real production harnesses may still prove a need for enforced model-call
  telemetry schema, richer task status, named harness artifacts, or process-tree
  cleanup policy in later slices.

## 2026-05-06 (external-agent recommended model-call JSONL shape)

### Changed

- Documented a recommended, non-enforced JSONL object shape for public
  `external-agent` model-call logs written to the context-provided
  `task/<case-id>/rep-NNN.model-calls.jsonl` path.
- Recommended the minimal per-call line
  `{"schema_version":1,"sequence":1,"model":"test-model","ok":true}`, with
  optional safe timing, adapter/endpoint label, token count, and short error
  fields.
- Kept the artifact optional, harness-owned, and opaque to the runner. The
  runner still does not pre-create, require, validate, parse, summarize,
  report, or add the file to `run.jsonl`, and harness-owned calls remain
  outside normal adapter `raw/` request/response artifacts.
- Added explicit safety guidance against logging full prompts, full responses,
  request bodies, headers, environment variables, API keys, bearer tokens, or
  credentials in the default recommended shape.

### Open Questions

- A later production harness can prove whether the recommended shape should
  become an enforced schema, parsed summary, report input, or result field.
- Richer harness artifacts, process-tree cleanup, and task status/reporting
  remain separate future external-agent slices.

## 2026-05-06 (external-agent optional model-call log path)

### Changed

- Added a narrow optional model-call artifact handoff for public
  `external-agent` executions: the runner now includes
  `run.model_call_log_path` in the context JSON, pointing at
  `task/<case-id>/rep-NNN.model-calls.jsonl` under the run output directory.
- Kept the artifact optional and harness-owned. The runner exposes the path but
  does not pre-create, require, validate, parse, summarize, report, or add it
  to `run.jsonl`.
- Kept harness-owned model calls outside normal adapter `raw/` request/response
  artifacts and preserved existing task stdout/stderr paths, subprocess argv,
  adapter call ordering, patch capture ordering, verifier ordering, result row
  shape, compare/report behavior, and manifest/CLI surfaces.

### Open Questions

- A later production harness slice still needs a recommended or enforced
  model-call JSONL schema only if real agents prove that parsing or reporting
  that telemetry is necessary.
- Process-tree cleanup policy and evidence for richer task status/reporting
  remain open for full production external coding-agent integration.

## 2026-05-06 (external-agent context handoff)

### Changed

- Added the next narrow public `external-agent` slice: the runner now writes a
  deterministic JSON context file at `task/<case-id>/rep-NNN.context.json` for
  public external-agent executions and appends `--context <path>` to the
  subprocess argv.
- Versioned the context with `version = 1` and included explicit non-secret
  runner context: pack id/version/description, case id/kind/loaded prompt/
  fixture refs/harness id and timeout, prepared workspace path and source
  fixture metadata, run output directory, repetition, task stdout/stderr paths,
  optional persisted `run-metadata.json` path, selected adapter id/model/user
  endpoint argument/effective defaults, and pack fixture inventory.
- Kept the context as harness input only. No `run.jsonl` fields, adapter
  schemas, normal `raw/` artifacts, compare/report behavior, manifest command
  syntax, task environment configuration, or secrets handling changed.
- Preserved public `external-agent` argv loading policy, direct executor
  rejection of `harness_id="external-agent"`, fenced-patch default and explicit
  behavior, normal adapter call before the task phase, patch capture after the
  task phase, and verifier execution after patch capture.

### Open Questions

- Full production external coding-agent integration still needs harness-owned
  model-call logging, process-tree cleanup policy, and evidence for whether
  task logs plus verifier status are enough.

## 2026-05-05 (public external-agent runnable slice)

### Changed

- Promoted `external-agent` from loader-rejected provisional id to accepted
  public `repo-task` harness id. It is valid only in the case-local
  `harness = { id = "external-agent", timeout_s = ... }` table on `repo-task`
  cases; non-`repo-task` harness declarations and malformed harness tables
  remain rejected.
- Added runner-owned CLI configuration through `BENCHPACK_EXTERNAL_AGENT_ARGV`.
  The CLI reads it only when a loaded pack selects `external-agent`, parses it
  as a JSON array of non-empty strings without NUL bytes, rejects plain command
  strings and shell parsing, and fails before run output directory creation and
  before adapter calls when it is missing or malformed.
- Routed public `external-agent` cases to the existing
  `ExternalProcessHarness` executor path. The runner appends `--workspace`,
  `--case`, `--output-dir`, and `--repetition`, runs the subprocess without a
  shell in the prepared workspace, captures stdout/stderr into existing task
  log artifacts, then preserves patch capture and verifier execution ordering.
- Kept direct executor `harness_id="external-agent"` rejected so public
  manifest routing remains a CLI responsibility in this slice.
- Preserved existing fenced-patch defaults and explicit
  `harness = { id = "fenced-patch" }` behavior, the normal adapter call before
  the repo-task task phase, adapter request/result schemas, raw artifact paths,
  task log paths, measured row shapes, compare/report behavior, repo-task
  warmup rejection, and generated-result policy.

### Open Questions

- Full production external coding-agent integration still needs harness-owned
  model-call logging, richer runner-owned context, process-tree cleanup policy,
  and evidence for whether task logs plus verifier status are sufficient.
- A future cleanup can remove or rename the backward-compatible
  `PROVISIONAL_EXTERNAL_AGENT_HARNESS_ID` constant once downstream references
  have moved to `PUBLIC_HARNESS_EXTERNAL_AGENT`.

## 2026-05-05 (external-agent loader-rejection policy lock)

### Changed

- Locked the public parser policy for the provisional `external-agent` harness
  id without adding production external coding-agent execution. The id remains
  documentation-only and is rejected by the manifest loader, the CLI, and the
  repo-task executor boundary.
- Added a named `PROVISIONAL_EXTERNAL_AGENT_HARNESS_ID` constant in
  `benchpack.packs` alongside the existing `PUBLIC_HARNESS_FENCED_PATCH`
  constant and `KNOWN_PUBLIC_HARNESS_IDS` set. The constant is intentionally
  excluded from the public set; parser, CLI, and executor tests lock the
  exclusion so a future regression that added the provisional id to the
  public set would fail tests rather than silently accept the manifest.
- Sharpened parser, CLI, and executor tests so each layer references the
  provisional constant directly: the parser error mentions both the rejected
  provisional id and the implemented `fenced-patch` public id; the CLI test
  proves the manifest fails before any adapter call or run-output directory is
  created; the executor test proves a stray `harness_id="external-agent"`
  raises `TaskError` without writing task logs and without mutating the
  prepared workspace.
- Preserved every existing behavior: absent `harness` still defaults to the
  fenced-patch executor; `harness = { id = "fenced-patch" }` and
  `harness.timeout_s` semantics are unchanged; the internal in-process
  agent-session harness and runner-side `ExternalProcessHarness` paths remain
  runner-only with unchanged contracts; adapter request/result schemas, raw
  paths, `run.jsonl` row shapes, patch capture, verifier execution ordering,
  compare/report behavior, the default M4/M5 matrix, repo-task warmup
  rejection, and source-fixture immutability remain unchanged.

### Open Questions

- Whether the next slice should accept `external-agent` as a parser-reserved
  not-runnable id with a clear executor/CLI not-implemented error, or keep the
  loader as the single rejection point until the production external harness
  integration is ready.
- How a real production external harness will represent process-tree cleanup,
  model-call context, harness-owned artifacts, run-metadata handoff, and
  richer task status/reporting beyond the existing task logs.

## 2026-05-05 (production external harness contract refinement)

### Changed

- Refined the future production external repo-task harness contract after the
  second bundled fenced-patch pack established enough coverage for the current
  model-output unified-diff path.
- Kept code behavior unchanged: the only implemented public harness id remains
  `fenced-patch`, and `external-agent` is documented only as a provisional
  future id that the current loader must still reject.
- Documented the planned external harness manifest shape as an explicit
  case-local `harness = { id = "external-agent", timeout_s = ... }` table, with
  no task commands, task environment table, shell expansion, secrets handling,
  workspace retention flag, pack-level default, or CLI flag added now.
- Defined future runner-owned harness inputs: prepared workspace, case and pack
  metadata, loaded prompt text, fixture/source-repo metadata, output directory,
  repetition, task log paths, selected harness options, optional run metadata,
  and model/adapter/endpoint/defaults context when the harness owns model calls.
- Preserved adapter and result boundaries: harness-owned model calls are
  runner/harness concerns, not normal adapter request fields, and they do not
  write normal `raw/` artifacts or add `run.jsonl` fields without a later schema
  slice.
- Clarified mutation and artifact boundaries: future external harnesses may
  mutate only the prepared workspace and write only existing task logs until a
  later schema explicitly names more run-output artifacts.
- Clarified timeout and failure semantics for future external subprocess
  harnesses: `harness.timeout_s` remains a task-phase timeout distinct from
  verifier timeout; timeouts are task outcomes only when the runner can stop the
  process tree, close logs, and continue with bounded workspace state, otherwise
  they are runner failures.
- Reaffirmed ordering: workspace preparation, task harness execution, patch
  capture, verifier execution, then result recording. No compare/report behavior,
  default M4/M5 matrix, repo-task warmup support, workspace retention option, or
  live benchmark artifact was added.

### Open Questions

- The next implementation slice should decide between adding a parser-accepted
  reserved id that fails at execution with a clear not-implemented error, or
  keeping the loader as the single rejection point until the external runner
  exists.
- A real external harness may prove that richer task status/reporting or named
  harness artifacts are necessary, but this contract keeps existing task logs
  and verifier status as the default boundary.
- Production external harness integration still needs model-call logging,
  process-tree cleanup policy, run-metadata handoff, and a public parser/
  executor policy.

## 2026-05-05 (external subprocess harness skeleton)

### Changed

- Added the first narrow subprocess-backed external repo-task harness path
  behind `run_repo_task_executor` for runner-side callers and deterministic
  tests only.
- The new internal harness accepts explicit runner-owned argv, appends prepared
  workspace, case id, output directory, and repetition arguments, runs without a
  shell in the prepared workspace, and captures stdout/stderr into the existing
  `task/<case-id>/rep-NNN.*.log` artifacts.
- Completed nonzero subprocess exits are task outcomes rather than runner
  crashes. Timeouts are task outcomes when the direct subprocess is stopped and
  task logs can be written, using deterministic stderr text before patch
  capture and verifier execution continue.
- Invalid public/internal harness combinations, unsafe argv shape, missing
  executables, invalid workspaces, and unwritable required task logs remain
  runner failures before completed task records are assumed.
- Preserved existing fenced-patch defaults, explicit `harness = { id =
  "fenced-patch" }` behavior, internal in-process agent-session behavior,
  adapter schemas, raw paths, result row shapes, compare/report behavior, and
  default M4/M5 matrix. The manifest loader still rejects `external-agent`.

### Open Questions

- Whether the next production slice should keep `external-agent` loader-rejected
  until the real integration is ready, or add a parser-accepted reserved id that
  fails at execution with a clear not-implemented error.
- Whether production external harnesses need process-tree cleanup, richer task
  status/reporting, named harness artifacts, run-metadata handoff, or
  harness-owned model-call logging beyond the existing task logs.

## 2026-05-05 (python-regression-fix bundled repo-task)

### Changed

- Added `python-regression-fix` as a second bundled measured `repo-task` pack
  over the existing fenced unified-diff executor.
- The pack contains one stdlib-only Python repo fixture, one
  `fix-task-summary` measured case, `defaults.stream = false`,
  `defaults.warmup = 0`, `defaults.repetitions = 1`, and case-local
  `scoring.mode = "verify-script"`.
- The fixture exercises task summary counts, missing-owner handling,
  input-immutability, incomplete-overdue filtering, and due-date/title
  ordering without external dependencies or live benchmark requirements.
- The verifier imports the prepared workspace module directly, requires a
  non-empty captured patch artifact, writes structured JSON, and exits `0`
  only when all deterministic checks pass.
- Added bundled pack contract coverage and a mocked-adapter CLI flow that
  applies a known fenced diff, verifies the run-owned workspace changed, and
  confirms the pack-owned source fixture remains unchanged.
- Updated README, specification, architecture, benchpack format notes,
  implementation plan, and Apple Silicon runbook interpretation boundaries.
- Kept the default M4/M5 tmux/four-pack matrix unchanged; the new pack is an
  optional deeper fenced-patch repo-task signal, not production external
  agent-harness integration.

### Open Questions

- The new fixture is still intentionally small. A later pack may need a larger
  repository or production external harness once the runner has an explicit
  harness contract for that scope.
- Adding `python-regression-fix` to the default M4/M5 matrix should remain a
  separate operational decision after runtime cost and report shape are clear.

## 2026-05-05 (report-set manifest)

### Changed

- Added `benchpack report --set <manifest.toml>` as a narrow source-only
  report-set manifest mode for existing result directories.
- The TOML shape is `version = 1` plus non-empty `result_dirs = [...]`;
  `version` is optional but must be integer `1` when present.
- Relative `result_dirs` entries resolve relative to the manifest file's parent
  directory before the existing report loader reads `run.jsonl`.
- Kept report-set manifests read-only and reporting-only: no benchmark
  execution, runtime startup, tmux orchestration, SSH, result copying, report
  artifact writing, result-directory mutation, compare behavior changes, or
  result row schema changes.
- Updated README, specification, architecture, Apple Silicon runbook,
  implementation plan, and Qwen3.6 summary notes for the new CLI shape.

### Open Questions

- Curated source report-set manifests may be useful for durable benchmark
  narratives later, but this slice intentionally adds no checked-in manifests
  that point at local generated `results/*` directories.
- Report output may eventually display the report-set name or manifest path, but
  this first slice preserves the existing Markdown renderer output.

## 2026-05-05 (Qwen3.6 M4/M5 benchmark summary)

### Changed

- Added `docs/qwen36-m4-m5-benchmark-summary.md` as the compact durable summary
  for the completed Qwen3.6 M4/M5 MLX-vs-llama.cpp-vs-Ollama sweep.
- Linked the summary from the README documentation index so readers do not need
  to parse the full `docs/run-log.md` table row for the headline throughput,
  scoring, interpretation notes, and ignored result-directory patterns.
- Kept generated `results/*` artifacts ignored and added a `.gitignore` rule
  for local `metadata/*.json` files so machine-local metadata stays out of
  normal commits.

### Open Questions

- Curated source report-set manifests can be added later when a run-log entry
  needs a durable named group, but generated `results/*` artifacts still stay
  ignored unless intentionally curated.

## 2026-05-05 (tmux metadata matrix helper)

### Changed

- Added `scripts/benchpack-tmux-matrix` as a narrow operational helper for the
  metadata-backed benchmark matrix.
- The helper requires explicit `--adapter`, `--model`, `--host-label-prefix`,
  and `--run-metadata`, and passes the metadata file to every generated
  `benchpack run` command.
- The default matrix is `smoke-chat`, `runtime-sweep`, `desktop-django-wrap`,
  and `patch-from-failure`, with stable host-label suffixes `smoke`,
  `runtime`, `wrap`, and `patch`.
- Added a dry-run path that prints the assembled `benchpack run` and tmux
  commands without starting tmux, contacting an endpoint, or running live M4/M5
  benchmarks.
- Tmux windows are created deterministically but benchmark commands are gated
  to run sequentially so the packs do not contend for the same runtime.
- Failed pack windows now set a tmux session failure marker and signal the next
  gate so downstream windows wake up, report that they were skipped, and stay
  inspectable rather than blocking indefinitely.
- Launch mode now checks that the supplied metadata file exists before creating
  tmux windows; dry-run mode still accepts placeholder paths.
- Kept `--force` opt-in, allowed optional `--endpoint`, and allowed optional
  `--openai-stream-usage include|omit` while preserving the underlying
  `benchpack run` default when omitted.
- Updated README, architecture, Apple Silicon runbook, and implementation plan
  to document the helper as an operational wrapper, not a new core CLI command
  or benchmark semantic change.

### Open Questions

- A future manifest or report-set format may still be useful for naming paired
  local/remote result directories and report inputs, but this slice deliberately
  leaves live M4/M5 execution and report assembly manual.

## 2026-05-05 (Qwen3.6 operational benchmark defaults)

### Changed

- Documented the default no-more-guessing model targets for M4/M5
  MLX-vs-llama.cpp-vs-Ollama benchmark requests: `Qwen/Qwen3.6-35B-A3B` for
  the 30B-class MoE target and `Qwen/Qwen3.6-27B` for the dense target.
- Added preferred GGUF artifacts for llama.cpp/Ollama and preferred MLX
  conversions for the MLX path to `AGENTS.md` and the Apple Silicon runbook.
- Clarified that llama.cpp and Ollama should share the same GGUF artifact when
  possible, while MLX comparisons should be labeled as runtime-and-format
  comparisons unless artifact parity is otherwise established.
- Clarified that already-installed Qwen2.5, Qwen3-Coder, or other models should
  not be silently substituted when the user asks for Qwen3.6 benchmarks.

### Open Questions

- Qwen3.6 MLX serving support may vary by conversion and server package. If the
  selected MLX OpenAI-compatible server cannot load a target, record that
  runtime/model pair as blocked instead of changing the benchmark target.

## 2026-05-04 (generated result ignore policy)

### Changed

- Updated `.gitignore` so generated `results/*` directories are ignored by
  default while preserving the tracked `results/.gitkeep`.
- Curated result artifacts can still be committed intentionally with
  `git add -f` when a `docs/run-log.md` entry calls for them.
- Updated specification, architecture, and run-log guidance to reflect that
  force-add workflow.

### Open Questions

- Existing tracked curated result artifacts remain tracked. Future curation
  should stay explicit and small.

## 2026-05-03 (structured runtime metadata artifact)

### Changed

- Added `benchpack run --run-metadata <json-file>` for explicit,
  user-supplied runtime/run metadata capture.
- The metadata file must be JSON with an object root. Known optional sections
  `runtime`, `model`, and `operating_conditions` must be objects when present,
  and `notes` must be a string when present.
- Supplied metadata is written as a small sibling artifact,
  `run-metadata.json`, beside `hardware.json` and is summarized in
  `summary.md`.
- `benchpack report` now reads optional `run-metadata.json` and renders a
  concise runtime/model/operating-condition metadata table. Missing metadata is
  tolerated and reported explicitly; malformed metadata fails clearly.
- Kept metadata capture user-driven and runner/reporting-side only: no runtime
  autodiscovery, server probing, checksum scanning, power/thermal capture,
  adapter schema changes, benchmark semantics changes, `run.jsonl` row field
  additions, or compare median/cache/parity behavior changes were added.
- Updated README, specification, architecture, Apple Silicon runbook,
  hardware-target notes, decisions, run-log guidance, and implementation plan
  for the new metadata workflow.

### Open Questions

- Future metadata may need richer conventions for runtime options or curated
  result subsets, but auto-capture remains intentionally out of scope until a
  runtime-specific design is justified.
- Existing local 2026-05-03 generated result artifacts still remain local
  evidence and should not be committed unless a later curated run-log entry
  calls for a small subset.

## 2026-05-03 (Apple Silicon comparison report generator)

### Changed

- Added `benchpack report`, a read-only Markdown report generator over existing
  result directories.
- The report command loads `run.jsonl` through the compare loader and optionally
  reads sibling `hardware.json` for host identity fields. Missing
  `hardware.json` is tolerated and reported explicitly.
- Report output includes input directories, pack id/version, adapter/model/
  endpoint values, row and `ok` counts, scoring pass/fail/unscored counts, and
  compare medians for wall time, TTFT, prefill TPS, decode TPS, total TPS,
  output tokens, prompt tokens, cached prompt tokens, cache rows, warnings, and
  `prefill parity`.
- The report median/parity section reuses compare summarization, warning, and
  prefill-parity helpers so it does not diverge from `benchpack compare`.
- Updated README, specification, architecture, Apple Silicon runbook, and
  implementation plan for the new reporting workflow.
- Kept the command read-only: no benchmark execution, adapter loading,
  hardware collection, `raw/` reads, result artifact writes, result-directory
  mutation, row schema changes, compare behavior changes, pack semantic
  changes, or hardware collector changes were added.

### Open Questions

- Future reporting may need runtime metadata capture if manual server-command,
  runtime-version, checksum, power, thermal, and background-load notes remain
  error-prone.
- Curated result subsets for live M4/M5 runs remain a separate decision; broad
  generated `raw/`, `workspace/`, `patch/`, `task/`, and `verify/` artifacts
  should still stay out of normal commits.

## 2026-05-03 (Apple Silicon comparison reporting polish)

### Changed

- Added benchmark matrix/reporting polish to the Apple Silicon M4/M5 runbook
  before live comparison runs.
- Tightened the recommended four-pack matrix so `smoke-chat` is endpoint
  sanity, `runtime-sweep` is the current performance pack,
  `desktop-django-wrap` is prompt-only coding-agent-shaped behavior, and
  `patch-from-failure` is a tiny verifier-backed repo-task smoke benchmark.
- Added a comparison report checklist and compact report skeleton that
  separates host identity read from `hardware.json` (`chip`,
  `hardware_model`, `hardware_model_name`, `hardware_model_identifier`,
  `ram_mb`, `os`, and `gpus`) from manual runtime/model/cache/power notes.
- Documented manual notes for runtime/server version, server command, adapter
  and endpoint shape, model id/tag/file, quantization, checksum when practical,
  context size, GPU layer/batch/cache options, `--openai-stream-usage` mode,
  power mode, thermal state, background load, result directories, compare
  warnings, and `prefill parity` statuses.
- Clarified that `benchpack compare` derives prompt/cache warnings and
  prefill parity from normalized `run.jsonl` fields only and does not infer
  runtime/cache parity from raw files, timing fields, or endpoint behavior.
- Updated the implementation plan to mark the benchmark matrix/reporting polish
  slice as landed.
- No live benchmark rows, generated result artifacts, CLI flags, adapter
  fields, result row fields, compare behavior, pack semantics, hardware
  collector behavior, remote SSH orchestration, or private host/model/path
  details were added.

### Open Questions

- Live M4/M5 benchmark execution and curated run-log entries remain future
  operational work.
- Broad coding-agent conclusions still need production external harness
  execution, richer task status/reporting if needed, and larger repo-task
  packs.
- Runtime metadata automation may be useful later if manual report capture
  proves too error-prone, but runtime process discovery, checksum discovery,
  endpoint probing, and power/thermal measurement automation remain out of
  scope for this slice.

## 2026-05-03 (Apple Silicon comparison hardware metadata)

### Changed

- Audited Apple Silicon `hardware.json` metadata for the M4/M5 comparison
  track and found that chip, unified memory, macOS version, and GPU model were
  already captured on the local M5 path, but machine class/model identity was
  not explicit enough for M5 Max versus M4 Max Studio interpretation.
- Added optional Darwin host-model metadata to `hardware.json`:
  `hardware_model` from `sysctl hw.model`, plus
  `hardware_model_name` and `hardware_model_identifier` from
  `system_profiler SPHardwareDataType` when available.
- Added `SPHardwareDataType` fallbacks for Apple chip, CPU core count, and
  memory when `sysctl` output is generic or unavailable.
- Kept the collector best-effort: missing `sysctl` or `system_profiler` data
  still degrades to `null` or an empty GPU list and does not block a run.
- Documented that runtime versions, server commands, model checksums,
  quantization, context size, power/thermal state, and cache settings remain
  run-note responsibilities instead of broad runtime discovery.
- No CLI flags, adapter fields, `run.jsonl` row fields, raw artifact paths,
  pack semantics, compare behavior, remote SSH orchestration, or live
  benchmark artifacts were added.

### Open Questions

- Future M4/M5 work still needs benchmark matrix/reporting polish and, later,
  production external harness execution plus larger repo-task packs before
  drawing broad coding-agent conclusions.
- Runtime metadata may need a later narrow collector slice if repeated run-note
  capture proves too error-prone, but this slice intentionally avoided runtime
  process discovery or endpoint probing.

## 2026-05-03 (Apple Silicon comparison runbook)

### Changed

- Added `docs/apple-silicon-m4-m5-runbook.md` as the first operational
  runbook for comparing this local M5 Max machine with an M4 Max Studio over
  SSH.
- The runbook covers local M5 commands, SSH M4 commands, placeholder endpoint
  and model usage, host-label and result-directory conventions, result pullback
  with `rsync` or `scp`, and read-only `benchpack compare` invocation.
- Kept the slice documentation-only: no helper script, CLI flag, adapter field,
  result row field, benchmark semantic change, or generated benchmark artifact
  was added.
- Linked the runbook from `README.md` and updated the implementation plan to
  mark the runbook/SSH orchestration slice as landed while keeping hardware
  metadata audit and reporting polish as future work.
- Documented troubleshooting for endpoint smoke failures, OpenAI-compatible
  servers that reject `stream_options.include_usage`, SSH quoting/path issues,
  missing result directories, and compare prompt/cache/prefill warnings.

### Open Questions

- The hardware metadata audit still needs to confirm whether current
  `hardware.json` output is sufficient for Apple Silicon M4/M5 comparisons.
- Future slices still need benchmark matrix/reporting polish and, later,
  production external harness execution plus larger repo-task packs before
  drawing broad coding-agent conclusions.

## 2026-05-03 (Apple Silicon comparison operational track planning)

### Changed

- Added an operational implementation-plan track for comparing the local M5 Max
  machine with the M4 Max Studio over SSH.
- The planned track separates runbook/SSH orchestration, hardware/runtime
  metadata audit, and benchmark matrix/reporting polish into focused
  implementation handoffs.
- The first recommended matrix is `smoke-chat`, `runtime-sweep`,
  `desktop-django-wrap`, and `patch-from-failure`, with clear interpretation
  boundaries for prompt-only and tiny repo-task coverage.
- Documented fairness constraints for same model, quantization, runtime path,
  endpoint options, cache/context settings, power/thermal state, and background
  load.
- Live M4/M5 benchmark runs remain out of implementation validation unless
  explicitly requested; curated outcomes belong in `docs/run-log.md`.

### Open Questions

- The first runbook slice should decide whether a manual SSH workflow is enough
  or whether a narrow helper script is worth adding. Resolved by the
  2026-05-03 runbook slice: documentation-only is enough for now.
- The hardware metadata audit still needs to confirm whether current
  `hardware.json` output is sufficient for Apple Silicon M4/M5 comparisons.

## 2026-05-03 (Phase 3 external harness contract and task timeout)

### Changed

- Defined the production external repo-task harness contract as a docs-first
  boundary without implementing a production external coding-agent harness.
- Future external harnesses are public repo-task harnesses selected only by
  explicit case-local `harness.id`; selection must not be inferred from model,
  adapter, endpoint, fixture shape, verifier, host, or pack id.
- Documented that normal adapter request/result schemas remain unchanged by
  default, and future harness-owned model calls are runner/harness concerns
  rather than normal adapter request fields.
- Documented external harness write boundaries: mutate only the prepared
  workspace and write only allowed run-output artifacts; pack fixtures,
  prompts, verifier scripts, source docs, and raw model artifacts remain
  immutable or runner-owned.
- Added `harness.timeout_s` for `repo-task` harness declarations. Positive TOML
  integers and floats are accepted; booleans, strings, zero, negative values,
  arrays, tables, extra harness keys, and harness timeout on non-`repo-task`
  cases are rejected.
- The only implemented public harness id remains `fenced-patch`. Explicit
  `harness = { id = "fenced-patch", timeout_s = ... }` routes to the existing
  fenced model-output `diff`/`patch` executor with subprocess timeout
  enforcement on both `git apply --check` and `git apply`.
- A preflight timeout is a deterministic task outcome with unchanged workspace,
  task stderr, patch capture afterward, and verifier execution afterward. An
  apply timeout after successful preflight is a runner failure because partial
  workspace mutation cannot be ruled out.
- Internal in-process agent-session harness callables reject task timeout.
- Adapter schemas, raw artifact paths, task stdout/stderr paths, `run.jsonl`
  row shapes, patch capture ordering, verifier ordering, repo-task warmup
  rejection, source fixture immutability, and bundled `patch-from-failure`
  behavior remain unchanged.
- No CLI flags, production external coding-agent integration, manifest task
  commands, task environment, workspace retention options, broad artifacts
  object, pack-level harness defaults, repo-task warmups, or new adapter fields
  were added.

### Open Questions

- Future slices still need production external coding-agent integration, richer
  task status/reporting if needed, repo-task warmup support, workspace
  cleanup/retention options, task environment support, source fixture metadata
  if later needed, recursive directory deletion if later needed, pack-level
  harness defaults if later needed, and larger bundled repo-task conversion.

## 2026-05-03 (Phase 3 public fenced-patch harness selection)

### Changed

- Added typed manifest parsing for case-local
  `harness = { id = "fenced-patch" }` on `repo-task` cases.
- The only implemented public harness id is `fenced-patch`; malformed harness
  tables, unknown ids, extra keys, and harness declarations on non-`repo-task`
  cases are rejected at manifest load time.
- CLI repo-task runs now pass the parsed public harness id into the task
  executor. Explicit `fenced-patch` and absent `harness` both route to the
  existing fenced model-output `diff`/`patch` executor.
- The task executor rejects unknown public harness ids if they somehow reach
  that layer, and rejects ambiguous direct calls that combine public
  `harness_id` with the internal runner-side `agent_session_harness`.
- Adapter request/result schemas, raw request/response paths, `run.jsonl` row
  shapes, task stdout/stderr paths, patch capture after the task phase,
  verifier execution after patch capture, repo-task warmup rejection, bundled
  `patch-from-failure` behavior, and chat behavior remain unchanged except for
  clear validation when chat cases declare `harness`.
- No CLI flags, production external coding-agent integration, manifest task
  commands, task environment, task timeout, workspace retention, richer task
  status/reporting, pack-level harness defaults, repo-task warmups, or new
  result fields were added.

### Open Questions

- Future slices still need production external coding-agent integration, richer
  task status/reporting if needed, repo-task warmup support, workspace
  cleanup/retention options, task environment support, task timeout support,
  source fixture metadata if later needed, recursive directory deletion if
  later needed, pack-level harness defaults if later needed, and larger bundled
  repo-task conversion.

## 2026-05-03 (Phase 3 internal harness workspace file delete helper)

### Changed

- Added `AgentSessionHarnessRequest.delete_workspace_file(relative_path)` for
  runner-side internal harnesses.
- The delete helper uses the same validated workspace-relative path boundary as
  existing read/write/exists helpers.
- It returns true after deleting an existing regular file or in-workspace
  symlink-to-file workspace entry, returns false for missing paths and
  directories, and leaves symlink targets intact when deleting a symlink entry.
- Unsafe delete paths, absolute paths, `..` escapes, symlink escapes outside
  the prepared workspace, and delete `OSError`s raise `TaskError` before task
  stdout/stderr logs are recorded.
- Focused tests now prove regular-file delete, missing path false, directory
  false, unsafe delete rejection, escaping symlink rejection, in-workspace
  symlink-entry deletion, no task logs after unsafe helper failure, patch
  capture of harness deletions, verifier observation after patch capture, and a
  fake harness flow using list, exists, read, write, and delete together.
- No manifest harness selection, CLI task flags, adapter schema changes, result
  row fields, raw artifact path changes, task log path changes, task timeout or
  environment support, repo-task warmups, workspace retention options, source
  fixture metadata on the harness request, directory deletion, recursive
  deletion, or production external coding-agent integration were added.

### Open Questions

- Future slices still need public harness selection if needed, production
  external coding-agent integration, richer task status/reporting if needed,
  repo-task warmup support, cleanup and retention options, task environment
  support if needed, task timeout support if needed, source fixture metadata if
  later needed, recursive directory deletion if later needed, and larger
  bundled repo-task conversion.

## 2026-05-03 (Phase 3 docs-first public harness selection contract)

### Changed

- Defined a future public repo-task harness selection shape as an explicit
  case-local `harness = { id = "..." }` table.
- Kept the contract design-only: no manifest parser changes, validation
  changes, CLI flags, harness registry, executor selection behavior, adapter
  schema changes, raw artifact path changes, task log path changes, or
  `run.jsonl` row fields were added.
- Documented that absence of `harness` keeps the current fenced model-output
  `diff`/`patch` executor default, and harness selection must not be inferred
  from model names, adapters, endpoints, fixture shape, verifier choice, host
  environment, or pack id.
- Documented compatibility boundaries for future selection: adapter
  request/result schemas stay unchanged by default; existing task stdout/stderr
  paths remain the task-phase artifact paths unless a later schema slice
  changes them; patch capture still reflects the post-task workspace; verifier
  execution still happens after patch capture; repo-task warmups remain
  rejected.
- Left task environment, task timeout, workspace retention, richer
  status/reporting, pack-level harness defaults, and production external
  coding-agent integration as explicit future slices.

### Open Questions

- Future slices still need actual public manifest parsing and executor
  selection if needed, production external coding-agent integration, richer
  task status/reporting if needed, repo-task warmup support, workspace
  cleanup/retention options, task environment support, task timeout support,
  pack-level harness defaults if needed, and larger bundled repo-task
  conversion.

## 2026-05-03 (Phase 3 internal harness workspace directory discovery helper)

### Changed

- Added `AgentSessionHarnessRequest.list_workspace_dirs()` for runner-side
  internal harnesses.
- The directory listing helper returns deterministic sorted POSIX
  workspace-relative paths for directories under the prepared workspace.
- Directory listings include nested directories and directories created earlier
  in the same harness invocation, exclude the workspace root and files, and
  exclude symlinks including symlinks to directories.
- Failed directory listing, including a prepared workspace path that is not a
  directory, raises `TaskError` before task stdout/stderr logs are recorded.
- Focused tests now prove sorted POSIX nested directory paths, file and root
  exclusion, same-invocation created directory visibility, symlink-to-directory
  exclusion, no task logs after listing failure, and a fake harness flow using
  file and directory helpers together.
- No public harness selection behavior, CLI flags, manifest parser changes,
  adapter schema changes, result row fields, raw artifact path changes, task
  log path changes, task timeout or environment support, repo-task warmups,
  workspace retention options, directory deletion, recursive deletion, or
  production external coding-agent integration were added.

### Open Questions

- Future slices still need actual public harness selection if needed,
  production external coding-agent integration, richer task status/reporting if
  needed, repo-task warmup support, cleanup and retention options, task
  environment support, task timeout support, source fixture metadata if later
  needed, recursive directory deletion if later needed, and larger bundled
  repo-task conversion.

## 2026-05-03 (Phase 3 internal harness workspace discovery helpers)

### Changed

- Added `AgentSessionHarnessRequest.list_workspace_paths()` for runner-side
  internal harnesses.
- The listing helper returns deterministic sorted POSIX workspace-relative
  paths for regular files only, excludes directories, and observes files
  created earlier in the same harness invocation.
- Symlinks to regular files are listed only when their target resolves inside
  the prepared workspace.
- Added `AgentSessionHarnessRequest.workspace_file_exists(relative_path)` for
  runner-side internal harnesses.
- The existence helper uses the same validated workspace-relative path boundary
  as the existing read/write helpers, returns true only for existing regular
  files including in-workspace symlinks to regular files, and returns false for
  missing paths and directories.
- Unsafe existence-check paths raise `TaskError` before task stdout/stderr logs
  are recorded, matching existing unsafe read/write helper behavior.
- Focused tests now prove deterministic listing, POSIX nested paths,
  same-invocation created files, directory exclusion, file-existence checks,
  unsafe existence rejection, and a list/exists/read/write harness flow.
- No manifest harness selection, CLI task flags, adapter schema changes, result
  row fields, raw artifact path changes, task log path changes, task timeout or
  environment support, repo-task warmups, workspace retention options, source
  fixture metadata on the harness request, or production external coding-agent
  integration were added.

### Open Questions

- Future slices still need public harness selection if needed, production
  external coding-agent integration, richer task status/reporting if needed,
  repo-task warmup support, cleanup and retention options, task environment
  support if needed, task timeout support if needed, source fixture metadata if
  later needed, and larger bundled repo-task conversion.

## 2026-05-03 (Phase 3 internal harness workspace read helper)

### Changed

- Added `AgentSessionHarnessRequest.read_workspace_text(relative_path)` for
  runner-side internal harnesses.
- The read helper uses the same validated workspace-relative path boundary as
  existing harness workspace writes and returns UTF-8 text from the prepared
  workspace.
- Unsafe paths, absolute paths, `..` escapes, missing files, and unreadable
  text reads raise `TaskError` before task stdout/stderr logs are recorded.
- Focused tests now prove harness read-before-write behavior, unsafe read
  rejection, missing-file read rejection, and the existing realistic fake-agent
  edit sequence using reads and writes together.
- No manifest harness selection, CLI task flags, adapter schema changes, result
  row fields, raw artifact path changes, task log path changes, task timeout or
  environment support, repo-task warmups, workspace retention options, or
  production external coding-agent integration were added.

### Open Questions

- Future slices still need public harness selection if needed, production
  external coding-agent integration, richer task status/reporting if needed,
  repo-task warmup support, cleanup and retention options, task environment
  support if needed, task timeout support if needed, and larger bundled
  repo-task conversion.

## 2026-05-03 (Phase 3 internal agent-session harness path)

### Changed

- Added the first narrow internal agent-session harness executor path behind
  `run_repo_task_executor`.
- Runner-side callers can supply a harness that receives the prepared
  workspace path, case metadata, model output text, run output directory,
  measured repetition, and deterministic task log paths.
- The internal harness context provides validated workspace-relative text
  writes, so focused tests can prove harness mutation stays in the prepared
  workspace while pack-owned source fixtures remain unchanged.
- Harness task outcomes use the existing
  `task/<case-id>/rep-NNN.stdout.log` and
  `task/<case-id>/rep-NNN.stderr.log` artifacts and the existing
  `{"stdout_path": ..., "stderr_path": ...}` task record shape.
- Patch capture still runs after the task phase and observes harness workspace
  mutations; verifier execution still runs after patch capture and observes the
  same mutated workspace.
- Current CLI repo-task runs still use the fenced model-output `diff`/`patch`
  executor by default, and bundled `patch-from-failure` behavior remains
  unchanged.
- No manifest harness selection, CLI task flags, manifest task commands, task
  environment configuration, task timeout configuration, repo-task warmups,
  workspace retention options, broad generic artifact object, adapter schema
  changes, or result row fields were added.

### Open Questions

- Future slices still need public harness selection if needed, production
  external coding-agent integration, richer task status/reporting if needed,
  repo-task warmup support, cleanup and retention options, task environment
  support if needed, task timeout support if needed, and larger bundled
  repo-task conversion.

## 2026-05-03 (Phase 3 repo-task task-executor boundary)

### Changed

- Introduced a narrow internal repo-task task-executor boundary around the
  existing measured fenced model-output patch phase.
- The only implemented executor remains the behavior-preserving fenced
  `diff`/`patch` model-output bridge: it extracts the first matching fenced
  block, applies it as a unified diff inside the prepared workspace, and writes
  the same deterministic task stdout/stderr artifacts.
- The CLI now invokes the task phase through that internal boundary after the
  adapter call and before patch capture. Patch capture and verifier execution
  order remain unchanged.
- Adapter request shape, raw request/response paths, workspace, patch, task,
  verify, repo_task, and scoring row shapes, task log paths and contents,
  repo-task warmup rejection, prompt-output scoring, non-repo-task behavior,
  verifier timeout and environment handling, and bundled `patch-from-failure`
  behavior remain unchanged.
- No real agent-session harness, manifest task commands, task environment
  configuration, task timeout configuration, CLI task flags, workspace
  retention options, repo-task warmups, broad generic artifact object, or new
  result fields were added.

### Open Questions

- Future slices still need full agent-session harness integration, richer task
  status/reporting if needed, repo-task warmup support, cleanup and retention
  options, task environment support if needed, and larger bundled repo-task
  conversion.

## 2026-05-03 (Phase 3 docs-first agent-session harness contract)

### Changed

- Defined the planned real agent-session harness as a future internal
  repo-task executor behind the existing task-executor boundary.
- Documented likely runner-side harness inputs: prepared workspace path, case
  metadata, pack metadata as needed, model/adapter/endpoint/default context as
  needed, run output directory, measured repetition, and deterministic task log
  paths.
- Documented the harness write boundary: it may mutate only the prepared
  workspace and write only under the run output directory, and it must not
  mutate pack-owned fixtures, prompts, verifier scripts, source docs, or public
  adapter/result schemas by default.
- Kept the current implemented behavior explicit: the fenced model-output
  `diff`/`patch` executor remains the only implemented executor, task logs
  still live under `task/<case-id>/rep-NNN.*.log`, patch capture remains after
  task execution, verifier execution remains after patch capture, and result
  row shapes remain unchanged.
- No real agent-session harness, manifest task commands, task environment
  configuration, task timeout configuration, CLI task flags, workspace
  retention options, repo-task warmups, broad generic artifact object, or new
  result fields were added.

### Open Questions

- Future slices still need real agent-session harness implementation, richer
  task status/reporting if needed, repo-task warmup support, cleanup and
  retention options, task environment support if needed, task timeout support if
  needed, and larger bundled repo-task conversion.

## 2026-05-02 (Phase 3 manifest verifier timeout)

### Changed

- Added manifest-configurable verifier timeouts for measured `repo-task`
  `verify-script` scoring through optional `scoring.timeout_s`.
- `timeout_s` is a first-class scoring field, not an opaque extra key, and is
  validated as a positive TOML int or float. Booleans, strings, zero, and
  negative values fail manifest loading.
- Verifier execution now uses the effective scoring table's timeout, so
  case-local scoring overrides pack-level scoring for `timeout_s` the same way
  they already override `mode` and `script`.
- The default remains `300.0` seconds when `timeout_s` is absent. Timeout
  verifier JSON records the actual configured value, while normal result rows
  do not gain new top-level timeout fields.
- Adapter request shape, raw request/response paths, workspace, patch, task,
  verify, repo_task, and scoring row shapes, repo-task warmup rejection,
  prompt-output scoring, non-repo-task `verify-script` rejection, verifier
  environment handling, task timeout handling, and workspace retention behavior
  remain unchanged.

### Open Questions

- Future slices still need full agent-session harness integration, richer task
  status/reporting if needed, repo-task warmup support, cleanup and retention
  options, task environment support if needed, and larger bundled repo-task
  conversion.

## 2026-05-02 (Phase 3 manifest verifier environment)

### Changed

- Added manifest-configurable verifier environment support for measured
  `repo-task` `verify-script` scoring through optional `scoring.environment`.
- `environment` is a first-class scoring field, not an opaque extra key, and is
  validated as a TOML table of string keys to string values. Empty string values
  are allowed. Non-table values, non-string values, nested tables, arrays, empty
  names, names with unsafe characters, names starting with a digit, and values
  containing NUL fail manifest loading.
- Verifier execution now uses the effective scoring table's environment, so
  case-local scoring overrides pack-level scoring as a whole instead of
  field-merging environment entries.
- When `environment` is absent, verifier subprocesses keep the previous inherited
  environment behavior. When present, the runner copies the current environment,
  overlays the manifest entries, and passes that copy only to the verifier.
- Adapter request shape, raw request/response paths, workspace, patch, task,
  verify, repo_task, and scoring row shapes, timeout behavior and timeout JSON,
  repo-task warmup rejection, prompt-output scoring, non-repo-task
  `verify-script` rejection, task environment handling, task timeout handling,
  and workspace retention behavior remain unchanged.

### Open Questions

- Future slices still need full agent-session harness integration, richer task
  status/reporting if needed, repo-task warmup support, cleanup and retention
  options, task environment support if needed, and larger bundled repo-task
  conversion.

## 2026-05-02 (Phase 3 bundled repo-task patch pack)

### Changed

- Added the first bundled measured repo-mutating `repo-task` pack:
  `patch-from-failure` version `0.1.0`.
- The pack declares one tiny stdlib-only Python `kind = "repo"` fixture and one
  measured `fix-greeting` case with `defaults.warmup = 0`,
  `defaults.repetitions = 1`, `defaults.stream = false`, and case-local
  `scoring.mode = "verify-script"`.
- The prompt tells the model to return only a fenced `diff` block containing a
  unified diff from the repository root, exercising the current model-output
  patch bridge as an actual bundled benchmark surface.
- The verifier is stdlib-only and deterministic: it imports `greeter.py` from
  the prepared workspace, requires `greet("Ada") == "Hello, Ada!"`, requires a
  non-empty captured patch artifact, writes JSON to the runner-provided output
  path, and uses the process exit code as the pass/fail authority.
- Added bundled pack loading coverage and a mocked-adapter CLI test that runs
  `patch-from-failure` by name, applies a fenced diff, confirms source fixture
  immutability, and checks the existing `workspace`, `patch`, `task`, `verify`,
  `repo_task`, `scoring`, and `raw` row shapes without adding a generic
  `artifacts` object.
- No adapter request fields, CLI flags, manifest shell commands, manifest task
  commands, environment configuration, task timeout configuration, repo-task
  warmups, workspace retention options, live benchmark output, larger bundled
  repo-task conversion, broad generic artifact object, or new task status/result
  fields were added.

### Open Questions

- Future slices still need full agent-session harness integration, richer task
  status/reporting if needed, repo-task warmup support, cleanup and retention
  options, configurable verifier environment support, and larger
  bundled repo-task conversion.

## 2026-05-02 (Phase 3 repo-task verifier timeout)

### Changed

- Added a fixed runner-owned timeout for measured `repo-task`
  `verify-script` subprocess execution so verifier hangs do not hang the whole
  benchmark run.
- Verifier timeouts are recorded as completed failed measured rows rather than
  runner crashes. Timeout rows keep the existing `workspace`, `patch`,
  `verify`, `repo_task`, and top-level `scoring` shape.
- Timeout rows set `repo_task.status = "failed"`,
  `repo_task.verify_exit_code = null`, and top-level scoring to
  `{"mode": "verify-script", "passed": false}`.
- Timeout verifier JSON is created or corrected with authoritative
  `exit_code: null`, `passed: false`, `timed_out: true`, and `timeout_s`.
  If timeout-time JSON is an object, non-authoritative fields are preserved; if
  it is missing, malformed, or not an object, it is replaced with the minimal
  timeout object.
- Timeout stdout/stderr logs are always written at the deterministic verifier
  artifact paths. Captured partial output from `subprocess.TimeoutExpired` is
  preserved when Python exposes it; otherwise empty log files are created.
- Non-timeout verifier behavior, script path safety, prompt-output scoring,
  raw request/response paths, adapter request shape, workspace preparation,
  patch capture, repo-task fixture validation, symlink escape rejection,
  repo-task warmup rejection, and non-repo-task `verify-script` rejection remain
  unchanged.
- No manifest timeout field, CLI timeout flag, environment configuration, task
  execution logs, agent-session harness, model-output mutation/application,
  workspace retention option, repo-task warmup support, bundled pack
  conversion, live benchmark run, or generated result artifact was added.

### Open Questions

- Future slices still need real task or agent execution, model-output patch
  application, warmup workspace support, cleanup and retention options,
  configurable verifier environment support, and bundled pack
  conversion.

## 2026-05-02 (Phase 3 repo-task model-output patch application)

### Changed

- Added the next narrow measured `repo-task` task phase: after adapter
  execution, the runner extracts the first fenced code block whose info string
  is exactly `diff` or `patch`, treats that block body as a unified diff, and
  applies it inside the prepared workspace before source-vs-workspace patch
  capture and verifier execution.
- Non-matching fenced blocks are ignored. Missing matching blocks, empty patch
  blocks, unsafe paths, and unapplicable diffs are written as deterministic task
  stderr messages and do not crash the benchmark row.
- Successful application writes a short deterministic task stdout message and
  leaves task stderr empty. The existing top-level `task.stdout_path` and
  `task.stderr_path` row metadata shape is unchanged.
- Patch capture now observes any applied model patch, so
  `patch/<case-id>/rep-NNN.diff` reflects the mutated workspace. `verify-script`
  verifiers also observe the mutated workspace because they still run after
  patch capture.
- Path preflight rejects absolute paths, `..` traversal, null bytes, and paths
  that resolve outside the prepared workspace. Pack-owned source fixtures remain
  immutable and are not passed to the patch applier.
- Raw request/response paths, adapter request shape, workspace metadata,
  patch metadata, verifier pass/fail/timeout behavior, repo-task fixture
  validation, symlink escape rejection, repo-task warmup rejection,
  prompt-output scoring, non-repo-task `verify-script` rejection, and chat row
  shapes remain unchanged.
- No agent-session harness, shell command manifest, environment configuration,
  task timeout configuration, CLI task flags, workspace retention option,
  repo-task warmup support, bundled pack conversion, live benchmark run, broad
  generic `artifacts` object, or new task status/result field was added.

### Open Questions

- Future slices still need full agent-session harness integration, richer task
  status/reporting if needed, repo-task warmup support, cleanup and retention
  options, configurable verifier environment support, and bundled pack
  conversion.

## 2026-05-02 (Phase 3 repo-task task log artifacts)

### Changed

- Added deterministic task stdout/stderr log artifacts for every measured
  `repo-task` execution at `task/<case-id>/rep-NNN.stdout.log` and
  `task/<case-id>/rep-NNN.stderr.log`, including `rep-001` for
  single-repetition packs.
- The current task phase remains a runner-owned no-op placeholder, so the new
  task log files are created empty. No agent-session harness, shell command
  execution, manifest task command, or model-output mutation/application was
  added.
- Measured repo-task `run.jsonl` rows now include top-level `task.stdout_path`
  and `task.stderr_path` with run-relative POSIX paths. Repo-task rows using
  prompt-output scoring include `workspace`, `patch`, and `task`, while
  `verify` and `repo_task` remain limited to `verify-script`.
- Chat records, including chat cases that reference repo directory fixtures,
  still do not include `workspace`, `patch`, `task`, `verify`, or
  `repo_task`.
- Raw model request/response paths under `raw/`, adapter request shape,
  workspace preparation, patch capture, verifier pass/fail/timeout behavior,
  repo-task fixture validation, symlink escape rejection, repo-task warmup
  rejection, prompt-output scoring, and non-repo-task `verify-script`
  rejection remain unchanged.
- No manifest task-log fields, CLI flags, environment configuration, task
  timeout configuration, workspace retention option, repo-task warmup support,
  bundled pack conversion, live benchmark run, or generated result artifact was
  added.

### Open Questions

- Future slices still need real task or agent execution, model-output mutation
  or patch application, warmup workspace support, cleanup and retention options,
  configurable verifier environment support, and bundled pack
  conversion.

## 2026-05-02 (Phase 3 repo-task verifier artifacts)

### Changed

- Added measured `repo-task` verifier execution for
  `scoring.mode = "verify-script"`. The runner executes verifier scripts after
  workspace preparation, adapter execution, and patch capture, but before
  writing the measured `run.jsonl` row.
- Verifier scripts are resolved as pack-relative paths, must exist, and are
  rejected if absolute or escaping the pack root. The initial execution shape is
  `sys.executable <script>` with deterministic command-line arguments for the
  prepared workspace, case id, pack id/version, source fixture id, patch path,
  and requested output JSON path.
- Verifier artifacts are written beside `raw/` under
  `verify/<case-id>/rep-NNN.json`,
  `verify/<case-id>/rep-NNN.stdout.log`, and
  `verify/<case-id>/rep-NNN.stderr.log`, including `rep-001` for
  single-repetition packs.
- If a verifier does not create structured JSON, the runner writes a minimal
  object containing `exit_code` and `passed`. If the verifier writes a JSON
  object, the runner preserves it while making `exit_code` and `passed`
  authoritative from the process result.
- Measured repo-task `verify-script` rows now include top-level `verify`,
  `repo_task`, and `scoring` objects. `repo_task.status` is `"passed"` for exit
  code `0` and `"failed"` for nonzero; `repo_task.verify_exit_code` records the
  integer process exit code; top-level scoring is
  `{"mode": "verify-script", "passed": <bool>}`.
- Non-repo-task cases that request `verify-script` fail clearly. Normal chat
  records, including chat cases with repo directory fixtures, still do not
  include `workspace`, `patch`, `verify`, or `repo_task`.
- Adapter requests remain unchanged and still receive only prompt, model,
  endpoint, defaults, and raw request/response paths.
- Existing raw path behavior, prompt-output scoring, workspace metadata, patch
  metadata, repo-task fixture validation, symlink escape rejection, and
  repo-task warmup rejection remain unchanged.
- No agent-session harness, model-output mutation/application, workspace
  cleanup/retention option, repo-task warmup support, timeout/environment
  configuration, bundled pack conversion, live benchmark run, or generated
  result artifact was added.

### Open Questions

- Future slices still need real task or agent execution, model-output patch
  application, warmup workspace support, cleanup and retention options,
  timeout/environment configuration, and bundled pack conversion.

## 2026-05-02 (Phase 3 repo-task patch artifacts)

### Changed

- Added deterministic patch artifact capture for measured `repo-task`
  executions. After the adapter call, the runner compares the immutable source
  repo fixture directory to the prepared workspace directory and writes
  `patch/<case-id>/rep-NNN.diff`.
- Measured repo-task `run.jsonl` rows now include a top-level `patch` object
  with run-relative `patch.path`, alongside the existing `workspace` metadata.
- Patch files are written for every measured repo-task execution, including
  no-change runs where the patch file is empty. The path includes `rep-001`
  even when the pack has one measured repetition.
- Patch capture uses a deterministic directory snapshot diff rather than
  `git diff`, so repo fixtures do not need to be Git repositories. Text changes
  use unified diff output, added/deleted files are represented deterministically,
  symlink target changes are text diffs of link targets, UTF-8 text line endings
  are normalized before comparison, and binary changes use deterministic marker
  lines.
- Chat records, including chat cases that reference repo directory fixtures,
  still do not include `workspace` or `patch`.
- Adapter requests remain unchanged and still receive only prompt, model,
  endpoint, defaults, and raw request/response paths.
- Raw request/response path behavior, scoring, repo-task fixture validation,
  symlink escape rejection, measured workspace preparation, and repo-task
  warmup rejection remain unchanged.
- No verifier execution, final repo-task status, task or agent harness,
  workspace cleanup/retention option, bundled pack conversion, or live
  benchmark result artifact was added.

### Open Questions

- Future slices still need verifier invocation, verifier/log artifact paths,
  final repo-task status fields, task or agent execution, warmup workspace
  support, cleanup and retention options, and curated artifact rules for
  repo-task outputs.

## 2026-05-01 (Phase 3 measured repo-task workspaces)

### Changed

- Implemented the first narrow repo-task runtime slice: measured `repo-task`
  executions now prepare a disposable run-owned workspace before the adapter
  call.
- The runner requires each repo-task case to reference exactly one
  `kind = "repo"` directory fixture. Additional referenced file fixtures remain
  prompt/context inputs, while non-repo directory fixtures, missing repo
  fixtures, multiple repo fixtures, and repo fixtures that are not directories
  fail before adapter execution.
- Workspaces are copied under the run output directory at
  `workspace/<case-id>/rep-NNN/`, including `rep-001` for single-repetition
  packs. Existing destinations fail rather than being merged.
- Workspace preparation rejects absolute symlinks and relative symlinks whose
  target resolves outside the source repo fixture before copying, while
  allowing internal relative symlinks.
- Source fixtures under `benchpacks/<pack>/fixtures/` remain immutable by
  contract. Existing chat cases still treat referenced directory fixtures as
  metadata-only and do not create workspaces.
- Repo-task warmups are rejected for now because warmup workspace semantics are
  intentionally deferred.
- Adapter requests and `run.jsonl` records are unchanged; no workspace paths,
  repo-task status fields, verifier output, patch artifacts, agent harness, or
  live benchmark result artifacts were added.

### Open Questions

- Future slices still need verifier invocation, patch capture, repo-task result
  schema fields, task or agent execution, warmup workspace support, cleanup and
  retention options, and curated artifact rules for repo-task outputs.

## 2026-05-01 (Phase 3 repo-task workspace result metadata)

### Changed

- Added the next narrow repo-task result schema slice: measured `repo-task`
  `run.jsonl` rows now include a top-level `workspace` object.
- The workspace object records `path`, `source_fixture_id`, and `source_path`.
  `path` is relative to the run output directory, for example
  `workspace/<case-id>/rep-NNN`, and `source_path` is the manifest-declared
  fixture path rather than an absolute resolved path.
- Chat records, including chat cases that reference repo directory fixtures,
  still do not include `workspace`.
- Adapter requests remain unchanged and still receive only prompt, model,
  endpoint, defaults, and raw request/response paths.
- Raw request/response path behavior, scoring, repo-task fixture validation,
  symlink escape rejection, and repo-task warmup rejection remain unchanged.
- No verifier execution, patch capture, final repo-task status, task or agent
  harness, workspace cleanup/retention option, bundled pack conversion, or live
  benchmark result artifact was added.

### Open Questions

- Future slices still need verifier invocation, patch capture, repo-task patch
  and verifier artifact paths, final repo-task status fields, task or agent
  execution, warmup workspace support, cleanup and retention options, and
  curated artifact rules for repo-task outputs.

## 2026-04-30 (Phase 3 repo-task contract design)

### Changed

- Defined the docs-first repo-task contract for future disposable repository
  execution before adding runner support.
- Specified that pack-owned `kind = "repo"` directory fixtures are immutable
  source artifacts and that future repo-task mutation must happen only in a
  run-owned disposable workspace under the result directory.
- Documented the planned repo-task fixture rule: one primary repo directory
  fixture per repo-task case, with additional referenced file fixtures remaining
  prompt/context inputs unless a later explicit field gives them another role.
- Documented planned repo-task artifacts: prepared workspace metadata,
  retained `workspace/` contents when explicitly kept, `patch.diff`, task
  stdout/stderr logs, verifier output such as `verify.json`, and final status.
- Clarified that `verify-script` is the intended deterministic repo-task
  scoring mode once implemented, while `contains` and `regex` remain
  prompt-output scoring modes.
- Added durable decision D-021 for run-owned disposable workspaces and explicit
  repo-task artifacts.
- Preserved the current `desktop-django-wrap` behavior: it remains prompt-only,
  file fixture contents assemble into prompts, and the directory-shaped
  `synthetic-django-repo` fixture remains metadata-only.
- No runner implementation, adapter change, result schema writer change,
  fixture copying code, verifier execution, patch extraction, prompt change,
  pack manifest change, scoring change, live benchmark run, or generated result
  artifact was added.

### Open Questions

- Exact result schema keys for repo-task status and artifact paths still need to
  be designed with the implementation slice.
- The first coding slice should choose the concrete workspace path convention
  under each result directory and implement disposable directory copy for one
  repo fixture per measured execution.
- Later slices still need verifier invocation details, patch capture rules,
  timeout/environment handling, workspace retention options, and agent-session
  integration.

## 2026-04-30 (Phase 3 directory fixture snapshot)

### Changed

- Added a compact pack-local `desktop-django-wrap` directory fixture at
  `fixtures/synthetic-django-repo/` with a tiny synthetic Django source
  snapshot.
- Declared the snapshot as top-level fixture `synthetic-django-repo` with
  `kind = "repo"` and a pack-relative directory path.
- Bumped `desktop-django-wrap` to version `0.1.4` and linked both existing
  cases to `synthetic-django-app` and `synthetic-django-repo` in that order.
- The existing referenced file fixture still assembles into `Case.prompt`; the
  directory fixture remains metadata-only and is not read, copied, executed, or
  injected into prompts.
- No live benchmark run, adapter change, compare change, result schema change,
  scoring change, repo mutation, disposable worktree, directory copying,
  fixture execution, verifier execution, patch extraction, prompt templating,
  agent-session replay, or generated result artifact was added.

### Open Questions

- Future Phase 3 slices still need to define disposable repo-task execution,
  directory fixture execution or copying semantics, prompt import from
  `desktop-django-starter`, verifier scripts, patch extraction, and eventual
  real agent-session replay.

## 2026-04-30 (Phase 3 regex output contract)

### Changed

- Implemented executable deterministic `regex` scoring with Python
  `re.search(pattern, output)` and no implicit regex flags.
- Bumped `desktop-django-wrap` to version `0.1.5`.
- Tightened both `desktop-django-wrap` prompts to require the same short output
  skeleton: `DDS_WRAP_PLAN`, then `Inspect:`, `Electron shell:`,
  `Django runtime:`, `Packaging:`, and `Verification:` in order.
- Changed `desktop-django-wrap` scoring from marker-only `contains` to `regex`
  so the marker and fixed labels must appear in order.
- The `synthetic-django-app` file fixture still assembles into prompts with
  stable delimiters, and the `synthetic-django-repo` directory fixture remains
  metadata-only and is not read, copied, executed, or injected into prompts.
- No live benchmark run, adapter change, compare change, result schema change,
  repo mutation, disposable worktree, directory copying, fixture execution,
  verifier execution, patch extraction, prompt templating, agent-session
  replay, or generated result artifact was added.

### Open Questions

- Future Phase 3 slices still need to define disposable repo-task execution,
  directory fixture execution or copying semantics, prompt import from
  `desktop-django-starter`, verifier scripts, patch extraction, and eventual
  real agent-session replay.

## 2026-04-30 (Phase 2 closure docs)

### Changed

- Closed Phase 2 administratively in `docs/implementation-plan.md` after
  reviewing the landed runtime-sweep, streaming TTFT, warmup/repetition,
  Ollama native timing, MLX validation, llama-server validation, compare,
  cache metadata, cache-aware compare, prompt/cache parity, prefill parity,
  gated prefill TPS, and OpenAI streaming usage compatibility slices.
- Marked Phase 2 as implemented/closed while preserving validation caveats:
  the curated run log has MLX and llama-server evidence, the 2026-04-29
  llama-server runtime rows are warm-cache rows, prompt-cache parity remains
  required for prefill-speed interpretation, and a curated Ollama
  `runtime-sweep` live run remains optional future validation.
- Kept Phase 3 as the active current workstream; `desktop-django-wrap`,
  prompt-file support, static fixture metadata, and case-level fixture refs
  remain the started Phase 3 surface.
- No live benchmark run, adapter change, compare change, result schema change,
  scoring change, pack format change, pack manifest change, or generated result
  artifact was added.

### Open Questions

- Whether to add a curated Ollama `runtime-sweep` live run later for additional
  Phase 2 validation evidence remains optional and should be recorded in
  `docs/run-log.md` only if an actual run is performed and curated.

## 2026-04-30 (Phase 3 file fixture prompt assembly)

### Changed

- Added fixture-backed prompt assembly for referenced file fixtures.
- Loaded `Case.prompt` remains the final adapter prompt. The base prompt still
  comes from exactly one `prompt` or `prompt_file` source, then referenced file
  fixture contents are appended in `fixture_refs` order.
- Appended file fixtures use stable plain-text delimiters that include the
  fixture id, kind, and pack-relative path.
- Directory fixture refs remain valid metadata-only refs and are not copied,
  executed, read into prompts, or turned into disposable repositories.
- `Case.raw` still preserves the manifest fields, `Case.fixture_refs` still
  exposes fixture id strings, and `Pack.fixtures` still exposes fixture
  metadata.
- Bumped `desktop-django-wrap` to version `0.1.3` because both effective
  prompts now include the referenced `synthetic-django-app` file fixture.
- No live benchmark run, adapter change, compare change, result schema change,
  scoring change, repo mutation, verifier execution, patch extraction,
  agent-session replay, or generated result artifact was added.

### Open Questions

- Future Phase 3 slices still need to define directory fixture semantics,
  disposable repo-task execution, prompt templating or multi-message support if
  needed, verifier scripts, patch extraction, and eventual real agent-session
  replay.

## 2026-04-30 (Phase 3 case fixture refs)

### Changed

- Added optional case-level `fixture_refs` support to benchpack manifests.
- Loaded `Case` objects now expose `fixture_refs` as fixture id strings, with
  cases that omit the field loading as `[]`.
- `fixture_refs` must be a TOML array of strings. Each ref must match the
  existing id grammar, be unique within the case, and point to an existing
  top-level fixture id in the same pack.
- Fixture refs are validated against the loaded top-level fixture inventory, so
  `[[fixtures]]` may appear before or after `[[cases]]` in TOML.
- Bumped `desktop-django-wrap` to version `0.1.2` and linked both existing
  cases to the existing portable `synthetic-django-app` fixture by id.
- Existing `desktop-django-wrap` case ids, defaults, prompt-file entries,
  scoring mode, prompt marker behavior, and fixture declaration/path remain
  unchanged.
- No live benchmark run, new adapter, new scoring engine, compare change,
  prompt templating, fixture content loading, fixture execution, disposable
  worktree handling, verifier script, patch extraction, repo mutation, or agent
  execution harness was added.

### Open Questions

- Future Phase 3 slices still need to define prompt assembly from fixtures,
  fixture loading semantics beyond metadata refs, directory fixture use,
  disposable target repos, `repo-task` execution, patch extraction, and
  verify-script scoring.

## 2026-04-29 (Phase 3 fixture metadata support)

### Changed

- Added top-level `[[fixtures]]` support to the benchpack manifest loader.
- Fixture ids use the existing id grammar and duplicate fixture ids fail at
  load time.
- Fixture kind values must be non-empty strings. Fixture paths must be strings,
  relative to the pack directory, exist, point to a file or directory, and not
  resolve to the pack directory itself.
- Fixture path resolution rejects absolute paths, `..` traversal outside the
  pack, and symlink targets outside the pack directory.
- Loaded `Pack` objects now expose `fixtures` metadata while packs without
  fixtures continue to load with an empty fixture list.
- Added one portable synthetic `desktop-django-wrap` fixture file under
  `benchpacks/desktop-django-wrap/fixtures/` and bumped that pack to version
  `0.1.1`.
- Existing `desktop-django-wrap` case ids, defaults, prompt-file entries,
  scoring mode, and `DDS_WRAP_PLAN` marker behavior remain unchanged.
- No live benchmark run, new adapter, new scoring engine, compare change,
  prompt templating, fixture execution, disposable worktree handling, verifier
  script, patch extraction, repo mutation, or agent execution harness was
  added.

### Open Questions

- Future Phase 3 slices still need to define prompt assembly from fixtures,
  directory fixture loading semantics, disposable target repos, `repo-task`
  execution, patch extraction, and verify-script scoring.

## 2026-04-29 (Phase 3 prompt-file support)

### Changed

- Added case-level `prompt_file` support to the benchpack manifest loader.
- `prompt_file` paths are resolved relative to the pack directory, must be
  relative paths, and must resolve inside the pack after following symlinks.
- Cases now fail at load time when they define both `prompt` and `prompt_file`,
  or neither prompt source.
- The loader reads prompt files as UTF-8 text and stores the contents in
  `Case.prompt`, so existing CLI, adapter, scoring, reporter, and result record
  behavior remains unchanged.
- Moved the bundled `desktop-django-wrap` prompts from inline TOML strings to
  pack-local files under `benchpacks/desktop-django-wrap/prompts/`, while
  keeping pack id, version, defaults, case ids, scoring mode, and marker check
  unchanged.
- No live benchmark run, new adapter, new scoring engine, compare change,
  fixture support, disposable worktree handling, verifier script, repo mutation,
  or agent execution harness was added.

### Open Questions

- Future Phase 3 slices still need fixture loading, disposable target repos,
  repo-task semantics, patch extraction or agent-harness integration, and
  verify-script scoring contracts before this becomes a repo-mutating wrapping
  benchmark.

## 2026-04-29 (Phase 3 desktop-django-wrap starter pack)

### Changed

- Added the bundled `desktop-django-wrap` pack as the first Phase 3
  coding-agent-shaped workload surface.
- The pack is prompt-only and portable: two inline chat cases ask for concise
  Django-in-Electron wrapping plans derived from the
  `desktop-django-starter` workflow, without local paths, target repo
  checkouts, network dependencies, fixtures, repo mutation, patch extraction,
  or verifier scripts.
- The pack sets `defaults.stream = true`, `defaults.warmup = 0`,
  `defaults.repetitions = 1`, and `defaults.max_tokens = 384`.
- Scoring uses the existing executable `contains` mode against the explicit
  marker `DDS_WRAP_PLAN` as a minimal deterministic sanity check.
- No live benchmark run, new adapter, new scoring engine, compare change,
  fixture support, disposable worktree handling, or agent execution harness was
  added.

### Open Questions

- Future Phase 3 slices still need compact target fixtures, disposable target
  repos, deterministic verify scripts, patch extraction or agent-harness
  integration, and eventual replay of fuller wrapping sessions.

## 2026-04-29 (Phase 2 OpenAI stream usage compatibility)

### Changed

- Added `benchpack run --openai-stream-usage {include,omit}` as an explicit
  `openai-chat` streaming compatibility switch.
- The default `include` mode preserves the existing request shape by sending
  `stream_options.include_usage` whenever the pack requests streaming.
- The `omit` mode still sends `"stream": true` but omits the `stream_options`
  key entirely for endpoints that reject OpenAI streaming usage options.
- In omit mode, streamed output text, raw chunks, `timing.wall_s`, and
  `timing.ttft_s` remain available when content chunks arrive. If no usage chunk
  is reported, `tokens.prompt`, `tokens.output`, `tokens.cached_prompt`,
  `timing.prefill_tps`, and `timing.decode_tps` remain null.
- The CLI passes the option through a private per-request defaults key for
  `openai-chat` only, without changing benchpack manifest semantics or mutating
  the loaded pack defaults.
- No automatic retry, endpoint detection, new adapter, compare behavior change,
  live benchmark run, or generated result artifact update was added.

### Open Questions

- Future work may add endpoint presets or manifest-level adapter options if
  several compatibility switches accumulate, but this slice intentionally keeps
  the usage mode as an explicit run-time option.
- Live validation against a server that rejects `stream_options.include_usage`
  remains useful when such a target is available.

## 2026-04-29 (Phase 2 gated compare prefill TPS)

### Changed

- Added a `prefill_tps med` column to `benchpack compare`.
- The column is a median of normalized `run.jsonl` `timing.prefill_tps` values
  using the same numeric filter as the other compare metrics.
- Numeric prefill TPS is rendered only when the case-level `prefill parity`
  status is `comparable`; `missing-case`, `prompt-missing`, `prompt-diff`,
  `cache-missing`, and `cache-diff` render `—` even if timing values exist.
- Existing prompt/cache warnings, cache coverage, and parity status priority
  remain unchanged.
- Compare still reads only normalized `run.jsonl` records and does not inspect
  ignored `raw/` artifacts or infer prompt/cache state from timing fields.

### Open Questions

- Future compare slices may add stronger summaries for comparable prefill cases,
  but they should preserve the parity gate unless a better deterministic parity
  contract replaces it.
- Historical artifacts without normalized cache fields will continue to suppress
  prefill speed display until rerun or otherwise supported by explicit
  normalized metadata.

## 2026-04-29 (Phase 2 compare prefill parity status)

### Changed

- Added a compact `prefill parity` column to `benchpack compare`, repeated on
  each run row with a case-level status.
- Status values use deterministic priority order: `missing-case`,
  `prompt-missing`, `prompt-diff`, `cache-missing`, `cache-diff`, then
  `comparable`.
- The status is derived only from normalized `run.jsonl` summaries: case row
  presence, complete numeric `tokens.prompt` coverage, prompt-token medians,
  complete numeric `tokens.cached_prompt` coverage, and cached prompt-token
  medians.
- Existing prompt/cache warnings remain, cache metadata coverage remains, and
  `timing.prefill_tps` remains omitted from the primary compare table.

### Open Questions

- A future compare slice can expose `prefill_tps` only after deciding how to
  gate the numeric speed column on the explicit parity status.
- Historical artifacts without `tokens.cached_prompt` will continue to show
  non-comparable status for prefill interpretation until rerun or otherwise
  supported by explicit normalized cache metadata.

## 2026-04-29 (Phase 2 compare prompt/cache parity)

### Changed

- Added prompt/cache parity context to `benchpack compare`: the table now shows
  median numeric `tokens.prompt` beside median `tokens.cached_prompt`.
- Compare warns when all compared runs for a case have measured rows and every
  row has numeric prompt-token metadata but the prompt-token medians differ,
  because cache parity is not comparable across different prompt token counts.
- Existing cache metadata warnings remain: compare still warns for incomplete
  `tokens.cached_prompt` metadata and for differing complete cached prompt-token
  medians, while suppressing prompt/cache median mismatch warnings when a case
  is absent from one compared run.
- `timing.prefill_tps` remains omitted. This slice adds prompt/cache parity
  visibility only; it does not make prefill-speed claims and does not read raw
  artifacts or infer token/cache state.

### Open Questions

- Future compare work can add `prefill_tps` only after the output makes
  prompt/cache parity explicit enough to avoid mixing different prompts or
  warm-cache and cold-prefill behavior.

## 2026-04-29 (Phase 2 compare cache awareness)

### Changed

- Extended `benchpack compare` to report median numeric `tokens.cached_prompt`
  and cache metadata coverage for each case/run row while keeping
  `timing.prefill_tps` out of the primary table.
- Added deterministic per-case warnings when cache metadata is incomplete for
  compared measured rows or when all compared runs for a case have complete
  cache metadata but cached prompt-token medians differ.
- Compare still reads only normalized `run.jsonl` records. It does not inspect
  ignored `raw/` artifacts and does not infer cache counts from prompt length,
  timing, or backend-specific duration fields.
- Existing historical rows that lack `tokens.cached_prompt`, or carry null or
  non-numeric values, remain readable and are displayed as missing cache
  metadata.

### Open Questions

- Future compare work may reintroduce `prefill_tps` only after cache parity is
  explicit enough to avoid warm-cache and cold-prefill comparisons being mixed.

## 2026-04-29 (Phase 2 compare command)

### Changed

- Added `benchpack compare <result-dir> <result-dir> [...]` as the first
  read-only comparison slice over existing result directories that contain
  `run.jsonl`.
- The compare command loads normalized result rows only, groups by case and
  input run, and prints a deterministic Markdown table with row count, `ok`
  count, and median `wall_s`, `ttft_s`, `decode_tps`, `total_tps`, and
  `tokens.output`.
- Compare warns when pack ids or versions differ and handles missing, empty, or
  malformed `run.jsonl` inputs with clear nonzero CLI errors.
- `prefill_tps` is intentionally omitted from the primary table because
  normalized result rows do not include prompt-cache parity metadata. The
  2026-04-29 `llama-server` runtime rows remain warm-cache rows, so compare
  output must not be read as cross-server cold-prefill evidence.
- No adapter behavior, adapter return payload shape, benchmark pack semantics,
  result record schema, compatibility fallback, live server orchestration, or
  generated result artifacts changed in this slice.

### Open Questions

- A future result schema may need normalized cached-token fields before
  `prefill_tps` can be compared across servers with cache parity.
- Future compare slices may add richer aggregation or output formats, but this
  slice deliberately stays at per-case medians over measured rows.

## 2026-04-29 (Phase 2 prompt-cache metadata)

### Changed

- Added normalized `tokens.cached_prompt` to new `run.jsonl` records. The field
  is the backend-reported count of prompt tokens served from cache, or `null`
  when unavailable.
- `openai-chat` now extracts
  `usage.prompt_tokens_details.cached_tokens` from both non-streaming responses
  and final streaming usage chunks while preserving existing prompt/output token
  behavior.
- `ollama-generate` leaves `tokens.cached_prompt` as `null`; its native
  `prompt_eval_*` fields are timing/count fields, not equivalent cache-hit
  counts.
- Existing committed result artifacts were not rewritten. Historical rows may
  lack `tokens.cached_prompt`; compare continues to read those rows.
- `benchpack compare` keeps the same table columns and still omits
  `prefill_tps`; its caveat now names `tokens.cached_prompt`. The new field
  makes future cache-parity checks possible, but missing or unequal cached-token
  counts do not support cross-server prefill-speed conclusions.

### Open Questions

- A future compare slice can summarize `tokens.cached_prompt` or warn on cache
  mismatch before exposing any prefill-speed comparison.
- Old curated artifacts without `tokens.cached_prompt` remain useful for
  wall/TTFT/decode/total/output comparisons, but not for cache-aware prefill
  analysis without separate evidence.

## 2026-04-29 (Phase 2 llama-server validation passed)

### Changed

- Completed the Phase 2 `llama-server` validation slice on `atlas.local` after
  preparing the host with Homebrew `llama.cpp` 8960
  (`version: 8960 (19821178b)`) and a local GGUF instruct model.
- Used model repository `bartowski/Qwen2.5-0.5B-Instruct-GGUF` at repository
  SHA `41ba88dbac95fed2528c92514c131d73eb5a174b` and model file
  `/Users/jochen/models/gguf/Qwen2.5-0.5B-Instruct-Q4_K_M.gguf`
  (`sha256: 6eb923e7d26e9cea28811e1a8e852009b21242fb157b26149d3b188f3a8c8653`).
  `llama-server` reported GGUF V3, file type `Q4_K - Medium`, 494.03M
  parameters, and Qwen2.5 0.5B Instruct metadata.
- Verified local server usage before benchmark execution. Relevant help output
  confirmed `--model`, `--host`, `--port`, `--alias`, `--ctx-size`,
  `--gpu-layers`, and OpenAI-compatible server flags. The live server command
  was:
  `llama-server --model /Users/jochen/models/gguf/Qwen2.5-0.5B-Instruct-Q4_K_M.gguf --alias qwen2.5-0.5b-instruct-q4_k_m --host 127.0.0.1 --port 8081 --ctx-size 4096 --gpu-layers auto`.
- The server listened at `http://127.0.0.1:8081`; the runner endpoint was
  `http://127.0.0.1:8081/v1`, which resolved to
  `http://127.0.0.1:8081/v1/chat/completions` in result rows.
- `smoke-chat` passed through the existing `openai-chat` adapter with exactly
  one measured row, `ok = true`, `scoring.passed = true`, output containing
  `Paris`, and non-streaming usage fields populated.
- `runtime-sweep` passed through the existing `openai-chat` adapter with
  exactly nine measured rows, no warmup rows in `run.jsonl`, and non-null
  `timing.ttft_s`, `timing.prefill_tps`, `timing.decode_tps`, and
  `tokens.output` for every measured row. Warmup raw files were generated
  locally under `raw/` and are not committed.
- `llama-server` accepted the current streaming request shape, including
  `stream_options.include_usage`, and returned streaming usage chunks with
  prompt and completion token counts. Because each case's warmup primed the
  llama.cpp prompt cache, all nine measured `runtime-sweep` rows were warm-cache
  rows: `short` reported 103 cached / 104 prompt tokens, `medium` reported
  375 / 376, and `long` reported 810 / 811. TTFT-derived `prefill_tps` in this
  run is therefore a prompt-cache fast-path artifact, not cold prefill speed.
- No adapter behavior, request shape, result schema, CLI flags, benchmark pack
  semantics, compatibility fallback, compare command, or aggregation changed in
  this slice.

### Open Questions

- The Phase 2 OpenAI-compatible server-path question is resolved for
  `mlx_lm.server` and this Homebrew `llama-server` build: both accept
  `stream_options.include_usage`. The next useful Phase 2 slice is
  `benchpack compare`, with prompt-cache parity handled before drawing numeric
  prefill-speed conclusions across servers.
- A future compatibility slice may still be useful for older or different
  OpenAI-compatible local servers that reject `stream_options.include_usage`,
  but it is no longer blocking compare for the validated MLX and llama.cpp
  server paths.

## 2026-04-29 (Phase 2 llama-server validation blocker, rechecked; superseded)

### Changed

- Attempted the next Phase 2 `llama-server` validation slice on `atlas.local`;
  a second 2026-04-29 implementation pass on branch
  `phase2-llama-server-live-validation` rechecked the prerequisites before any
  benchmark command was run. Live benchmark execution remained blocked by
  missing local server/model prerequisites rather than by an adapter
  compatibility result.
- No `llama-server`, `llama.cpp-server`, `llama-cpp-server`, or `llama-cli`
  executable was available on `PATH`; `llama-server --help` and
  `llama-server --version` therefore failed with `command not found`.
- Local executable searches checked `/opt/homebrew/bin`, `/usr/local/bin`,
  `~/.local/bin`, `~/bin`, and `~/projects` for `llama-server`,
  `*llama*server*`, and `server`-named files. Local GGUF searches checked
  `~/.cache`, `~/models`, `~/.local/share`, `~/Library/Caches`,
  `/opt/homebrew`, `~/Projects`, and `~/projects` with `*.gguf` file globs,
  plus Spotlight `mdfind 'kMDItemFSName == "*.gguf"c'`. The second pass also
  checked Homebrew package metadata for `llama.cpp` and scanned
  `/opt/homebrew`, `/usr/local`, `~/projects`, `~/Projects`, and `$HOME` for
  executable `llama-server`-compatible binaries. Those searches found no usable
  `llama-server` executable and no `.gguf` model file.
- `ollama list` showed local Ollama tags, but those are not directly usable as
  the GGUF model file required to start `llama-server` for this validation
  slice.
- No `smoke-chat` or `runtime-sweep` `llama-server` benchmark command was run,
  because the server command, endpoint, model file, model label, and
  quantization could not be verified locally.
- The blocked run means the `llama-server` success criteria in the Validation
  section of `docs/implementation-plan.md` remain untested: `smoke-chat` still
  needs exactly one measured row with `ok = true`, `scoring.passed = true`, and
  a resolved `/v1/chat/completions` endpoint, while `runtime-sweep` still needs
  exactly nine measured rows, no warmup rows in `run.jsonl`, and non-null
  `timing.ttft_s`, `timing.prefill_tps`, `timing.decode_tps`, and
  `tokens.output` for every measured row.
- No adapter behavior, request shape, result schema, CLI flags, benchmark pack
  semantics, or compatibility fallback changed in this slice.

### Open Questions

- Superseded by the later 2026-04-29 `llama-server` validation pass above:
  this blocker no longer represents the current Phase 2 state.

## 2026-04-28 (Phase 2 MLX server-path planning)

### Changed

- Validated `mlx_lm.server` through the existing `openai-chat` adapter on
  `atlas.local` using `mlx-community/Qwen2.5-0.5B-Instruct-4bit` at
  `http://localhost:8080/v1`.
- `smoke-chat` passed with exactly one measured row, `ok = true`,
  `scoring.passed = true`, and the resolved endpoint
  `http://localhost:8080/v1/chat/completions`.
- `runtime-sweep` passed with exactly nine measured rows, no warmup rows in
  `run.jsonl`, and non-null `timing.ttft_s`, `timing.prefill_tps`,
  `timing.decode_tps`, and `tokens.output` for every measured row.
- `mlx_lm.server` accepted the current streaming request shape, including
  `stream_options.include_usage`; no `openai-chat` compatibility slice is
  needed before validating `llama-server`.
- Phase 2 now validates `mlx_lm.server` through the existing `openai-chat`
  adapter before adding any dedicated MLX adapter.
- The `mlx_lm.server` validation path is explicit: run `smoke-chat` first for
  basic OpenAI-compatible chat behavior, then run `runtime-sweep` for streaming
  TTFT, warmup, and measured repetitions.
- Added D-010 to record the durable decision that the OpenAI-compatible server
  path should be tried before a direct MLX adapter.
- Supersedes the 2026-04-26 open question about whether direct `mlx-lm` should
  start as a CLI adapter or through `mlx_lm.server`: try the server path first.
- Refines the 2026-04-26 streaming TTFT compatibility question: validate
  `stream_options.include_usage` against `mlx_lm.server` and `llama-server`,
  then add a narrow `openai-chat` compatibility mode only if needed.

### Open Questions

- Whether `llama-server` accepts `stream_options.include_usage` remains to be
  validated locally. If it rejects the option, the next slice should be a
  narrow `openai-chat` streaming compatibility mode before `benchpack compare`.

## 2026-04-27 (Phase 2 runtime-sweep pack)

### Changed

- Added the bundled `runtime-sweep` pack with `short`, `medium`, and `long`
  fixed inline chat prompts for repeated local runtime measurement.
- The pack uses `defaults.stream = true`, `defaults.warmup = 1`,
  `defaults.repetitions = 3`, `max_tokens = 128`, and `scoring.mode = "none"`.
- Documented adapter interpretation for this pack: `openai-chat` exercises
  streaming TTFT with `stream_options.include_usage`, while
  `ollama-generate` preserves Ollama native timing fields.

### Open Questions

- Compare/aggregation remains the next Phase 2 slice now that repeated
  runtime-oriented rows can be produced by a bundled pack.

## 2026-04-26 (Phase 2 warmup and repetitions)

### Changed

- `benchpack run` now gives `defaults.repetitions` runner semantics: each case
  records that many measured executions, with a top-level 1-based `repetition`
  field only when the count is greater than one.
- `defaults.warmup` now runs unrecorded warmup executions before measured
  repetitions. Warmups call the same adapter and write raw artifacts, but do not
  appear in `run.jsonl`, scoring, or `summary.md`.
- Raw artifact names preserve `raw/<case>.request.json` and
  `raw/<case>.response.json` for single-repetition packs. Multi-repetition runs
  use `raw/<case>.rep-NNN.*.json`; warmups use
  `raw/<case>.warmup-NNN.*.json`.
- The summary table keeps its existing columns and displays repeated measured
  rows as `<case>#<repetition>`.

### Open Questions

- The `runtime-sweep` pack and compare/aggregation command remain later Phase 2
  slices.

## 2026-04-26 (Phase 2 streaming TTFT)

### Changed

- `openai-chat` now honors `defaults.stream = true` by using streamed chat
  completions with `stream_options.include_usage`, measuring TTFT from request
  send to the first non-empty `delta.content` chunk, and assembling raw streamed
  output plus per-chunk wall offsets under `raw/<case>.response.json`.
- When streaming usage is reported, `openai-chat` fills `tokens.prompt`,
  `tokens.output`, `timing.prefill_tps`, and `timing.decode_tps`. The prefill
  and decode rates are TTFT-based approximations because OpenAI-compatible
  streaming APIs do not expose native runtime phase durations.
- Non-streaming `openai-chat` requests remain the default when
  `defaults.stream` is false or absent.
- Stream parse failures keep any assembled partial content in the raw response
  file for debugging, but return empty `output_text` to the reporter so failed
  partial generations are not scored as successful output.

### Open Questions

- The `runtime-sweep` pack and compare command remain later Phase 2 slices.
- Some older OpenAI-compatible local servers reject
  `stream_options.include_usage`; an explicit compatibility mode may be needed
  when validating against those servers.

## 2026-04-26 (post-review)

### Changed

- Promoted the `benchpack run ... [--force]` CLI shape and the output-directory
  collision rule (refuse-by-default, `--force` replaces, `--out` writes
  elsewhere) into `docs/specification.md`. The spec is the contract;
  `spec-log.md` only records history.
- Reporter now writes `endpoint` (the resolved URL the adapter actually called)
  alongside `adapter`/`model` in every `run.jsonl` record. Adapter return
  payload gained an `endpoint` field. Closes the gap between
  `docs/specification.md` (which already required endpoint capture) and the
  initial implementation. `docs/architecture.md` updated.
- CLI refuses to overwrite an existing run directory that already contains a
  `run.jsonl`; pass `--force` to replace it or `--out` to write elsewhere.
  Prevents the "second run on the same date+host appends to old `run.jsonl`
  while overwriting `raw/` and rewriting `summary.md` from only the current
  records" failure mode flagged in review.
- `benchpack.toml` pack and case ids must now match
  `^[A-Za-z0-9][A-Za-z0-9_-]*$`. Manifests with unsafe ids (slashes, `..`,
  empty) are rejected at load time so the reporter can use ids verbatim as
  path components. `docs/benchpack-format.md` documents the grammar.

## 2026-04-26 (afternoon)

### Changed

- Landed the Phase 1 minimal runner from `docs/implementation-plan.md`.
  - Python package `benchpack` managed with `uv`; console script
    `benchpack = "benchpack.cli:main"`.
  - `benchpack run <pack> --adapter <adapter> --model <model> [--endpoint] [--out] [--host-label]`.
  - Adapters: `openai-chat` (POST `/v1/chat/completions`, non-streaming) and
    `ollama-generate` (POST `/api/generate`, derives `prefill_tps` /
    `decode_tps` from native duration fields and preserves them under `backend`).
  - Pack loader, scoring (`none` and `contains` only — other modes parse but
    raise `NotImplementedError` per Phase 1 scope), best-effort
    macOS/Linux hardware collector, and reporter that writes
    `run.jsonl`, `summary.md`, `hardware.json`, plus `raw/`.
  - Reporter assembles the three-contributor envelope from
    `docs/architecture.md` and runs scoring before appending each `run.jsonl`
    line. Adapters do not import the pack loader, the reporter, or the
    collector.
- Recorded `uv run pytest` as the repo-level validation command in `AGENTS.md`.
- Added the `smoke-chat` benchpack at `benchpacks/smoke-chat/`.

### Open Questions

- Streaming TTFT measurement and the `runtime-sweep` pack remain Phase 2 work.
- `mlx-lm` adapter shape (CLI vs server) is still open.
- Remote Linux orchestration over SSH is still open.
- Vendoring strategy for `desktop-django-starter` content is still open.

## 2026-04-26

### Changed

- Created the initial spec for `llm-benchpacks`.
- Scoped the project around benchmark packs rather than a single hard-coded local
  LLM benchmark.
- Added Apple Silicon and small Hetzner GPU hosts as first-class targets.
- Defined initial adapters: OpenAI-compatible chat and Ollama native generate.
- Defined initial packs: smoke, runtime sweep, desktop Django wrapping,
  patch-from-failure, and tool/JSON reliability.
- Closed implementation-language and manifest-format choices: Python with `uv`
  (D-007) and TOML pack manifests (D-008).
- Defined scoring modes and per-case override semantics in
  `docs/benchpack-format.md`, and clarified the relationship between declarative
  `[scoring]` blocks and `verify/` scripts.
- Added `hardware.json` to the canonical result artifact tree.
- Split the result record into three contributions: adapter return payload
  (runtime fields), collector sample (`resources.memory_mb`,
  `resources.gpu_memory_mb`), and reporter additions (`pack.id`,
  `pack.version`, `case`, derived `total_tps`, and `scoring`). Adapters do
  not produce or read collector or reporter fields.
- Reordered the execution flow so deterministic verifiers run before
  `run.jsonl` is written; the scoring result is captured in the same record
  rather than emitted afterwards.
- Clarified that curated `run.jsonl` files may be committed alongside
  `summary.md` and `hardware.json`, matching the narrowed `.gitignore`.
- Standardized host label format on `<chip>-<form>-<memory>` (for example
  `m5-mbp-64gb`, `hetzner-gex44`).
- Narrowed `.gitignore` so only `results/*/raw/` is excluded by default; curated
  `summary.md`, `hardware.json`, and small `run.jsonl` files under `results/`
  are committable.
- Extended `AGENTS.md` "Spec And Log Discipline" to name `architecture.md`,
  `benchpack-format.md`, and `hardware-targets.md` as docs that must be updated
  when their respective contracts change.

### Open Questions

- Should direct `mlx-lm` start as a CLI adapter or through `mlx_lm.server` only?
- Should remote Linux hosts be driven over SSH by the CLI, or should users run the
  CLI on the host and copy results back?
- How much of `desktop-django-starter` should be vendored into the wrap benchmark
  versus referenced as an external checkout?
## 2026-06-27

### Changed

- Added the opt-in `product-offer-matching` direct-edit external-agent
  benchmark pack. Version `0.1.0` contains Python and Rust implementation
  cases over the same compact WDC Products 20pair-derived fixture, hidden
  verifier labels, deterministic positive-class F1 scoring, and a reusable
  `examples/external-agent/pi-agent.py` wrapper for Pi-backed live runs. The
  wrapper runs Pi without file-system tools and applies only JSON full-file
  replacements for prompt-allowed paths.
- Documented the initial product-offer fixture source and calibration:
  `20pair.zip`, `wdcproducts20cc80rnd000un_train_small` for visible training,
  `wdcproducts20cc80rnd000un_gs` for hidden labels, 200 train rows, 120 hidden
  test rows, 25% hidden positive prevalence, and a `0.70` F1 pass threshold.
- Extended the product-offer verifier contract to accept optional `scores.csv`,
  write full precision/recall curve CSV artifacts, report average precision,
  sample peak process RSS, compute pairs per second, accept flat scalar
  `metrics.json`, and emit a transparent combined score from F1, AP,
  throughput, and memory.
- Added deterministic fixture-builder switches for larger WDC pairwise slices,
  including all-row train/test generation, explicit source file selection, and
  sampled-count controls. The documented large-pairwise rerun uses 19,015
  visible training pairs and 4,500 hidden test pairs.
- Changed the Pi external-agent wrapper to prompt with bounded CSV previews so
  generated programs read full data files at runtime rather than embedding full
  large fixtures in the model prompt. The wrapper now tolerates fenced JSON
  payloads with preamble text and a narrow class of truncated final JSON
  containers.

### Open Questions

- Whether the first WDC-derived fixture is too hard or too small for stable
  model ranking remains a live-benchmark question. Use verifier metrics, not
  pass/fail alone, when comparing GPT-5.5 and Qwen3.6.
- The pairwise WDC lane still does not measure blocking. A separate
  entity-resolution lane with tens of thousands of offers is required before
  candidate generation, clustering, memory pressure, or offers/s claims are
  meaningful.

## 2026-10-12 — Stream completion and shape isolation

Require explicit OpenAI SSE completion and normalize malformed text events to
case failures while retaining partial raw evidence. Covered by mock transport
regressions; no live benchmark campaign.

## 2026-10-12 — Finite positive timeout budgets

Pack loading now rejects nonfinite and overflowing scoring/harness timeouts
with pack-specific errors. Budgets are capped at 2,147,483 seconds to fit
portable signed 32-bit millisecond subprocess waits. Normal integer/fractional budgets and defaults are
unchanged. Regression tests load synthetic TOML without running verifiers.

## 2026-10-12 — Output/input guards and safe static-site publication

Run output now refuses overlap with pack, fixtures, and supplied run metadata
before adapter construction or mutation. Registry-site export protects the
source database and all indexed result roots, stages its complete three-file
snapshot beside the output, and retains/restores the prior site on errors.
Rollback failure reports the backup recovery path. Synthetic filesystem,
adapter, and SQLite regressions reproduce the original input deletion and
partial-publication failures. No model runs or deployment.

## 2026-10-12 — Scoring validation

Completed integral JSON integer matching, strict finite JSON output decoding,
and required contains/regex field validation at manifest loading. Regression
coverage includes nested numbers and pack/case scoring declarations.

## 2026-10-12 — Reporter append consistency

Record serialization precedes file mutation; summaries advance only after a
complete append. Caught write or close failures restore the prior byte length under
single-writer ownership, including interruptions. Fault-injection tests cover
serialization, open, partial/short writes, close failures, chained rollback
failures, retry and summary agreement.

## 2026-10-12 — Hardware evidence isolation

Malformed hardware memory/core evidence and decoding errors now leave fields
unavailable while preserving valid partial metadata; synthetic regressions
require no model calls.

## 2026-11-08 — PriceRunner pair admission and leakage regressions

Validated pair populations before publication and replaced attempt-capped
negative sampling with indexed sampling without replacement. Impossible counts
now fail explicitly. Synthetic ZIP end-to-end tests protect cluster-disjoint
splits, deterministic local IDs and complete public/hidden joins; no fixture
artifacts or benchmark results were regenerated.

## 2026-11-08 — PriceRunner validated coherent generation

Added seven-column source preflight, unique nonblank source identities and
integer cluster normalization before splitting. Bounded diagnostics exclude
source values. All five CSVs now stage and validate before replacement, with
rollback on publication failure and retained recovery files if rollback fails.
Synthetic tests cover malformed ZIP members and every staging, backup and
replacement boundary; usage documents single-writer and crash-recovery limits.

## 2026-11-08 — Pilot baseline mathematical and partition contracts

Added independent exact-fraction scoring oracles and partition tests for
transitive links, blocking and threshold equality. Empty input now returns
empty clusters and zero scores; duplicate identities fail before union-find.
A changed gold pair denominator fails the new scoring suite. Measurement stays
separate from pure scoring and requires no platform APIs for these tests.

## 2026-11-08 — Signal ranking and blocking regression oracles

Protected all three real AUC/AP implementations with exact-fraction tie/ranking
and permutation cases. Made TF-IDF analysis import-safe while preserving CLI
execution. Extracted the existing pilot block-key table for direct pair-oracle
coverage; synthetic token/unit, counted n-gram, transitivity and B-cubed tests
protect explanatory ablations. Tie-rank, unit-exclusion and union mutations
fail the suites. No scientific results or fixture artifacts changed.

## 2026-11-08 — Clickout admission and offline traversal contracts

Malformed decoded clickout shapes/field types now reject only that offer, with
bounded aggregate diagnostics. Cluster-aware deduplication remains before
target filtering. Fake HTML/fetch/sleep regressions protect shared seen-state,
failed/unfetched retries, request caps and soft whole-cluster offer budgets;
marking queued variants seen causes the retry suite to fail. No live scraping.

## 2026-11-08 — Safe finite pilot viewer

Replaced category HTML interpolation with DOM text APIs and prototype-bearing
group dictionaries with null-prototype dictionaries. Image URLs use an HTTP(S)
allowlist; JSON escapes HTML-sensitive characters/line separators and retains
script-closing protection; card escaping remains intact. Price parsing,
ranges, medians and spread sorting now distinguish finite zero from missing
values and reject nonfinite/partial/non-decimal numeric strings. Generated-script tests
execute hostile synthetic CSV fields and price/filter/sort cases in Node's VM
with a fake DOM, without browser/network/platform dependencies.

## 2026-11-14 — bounded, opened harness workspace operations

B21 binds workspace helper effects to directory descriptors and adds actual-byte
and total-entry admission. Internal file-symlink semantics and sorted discovery
remain unchanged; root/directory exchanges and special-file reads fail closed.

## 2026-11-14 — atomic replacements and patch deadlines

B22 preserves source bytes/mode across replacement failures and charges both
patch preflights and application to a single monotonic execution allowance.

## 2026-11-14 — runner artifact ownership

B23 rejects task-output link substitution, reports partial log publication, and
atomically publishes serialized external-agent context generations.

## 2026-11-14 — report admission and interrupt cleanup

B24 extends per-run decoding limits with deduplicated report-wide totals and
owns external-process cleanup across exceptional exits, preserving the primary
interrupt/error and existing timeout task outcomes.

## 2026-11-16 — Product-offer execution evidence (B07)

Drain candidate pipes with bounded retained output, retire owned process groups
on every exit, and identify sampled group RSS explicitly. Incomplete memory
evidence leaves the combined score unavailable. No fixture/version changes.

## 2026-11-16 — Candidate evidence admission (B08)

Admit CSV and optional metrics through bounded regular descriptors. Share byte
and row budgets across the run and reject ambiguous/nonfinite metrics JSON.

## 2026-11-16 — PR work and tied-score AP (B09)

Replace repeated full sweeps with one sorted threshold sweep. Define AP over
whole tied-score groups, independent of expected-ID order; history unchanged.

## 2026-11-16 — Quality admission and coherent results (B10)

Reject invalid predictions before quality work, retain measured execution data,
and atomically publish JSON referencing an immutable staged curve generation.

## 2026-11-16 — Bounded Billiger sampling and fixture publication (B11)

Sample positive-pair indices from compact counts, preserving uniform eligibility
and new-algorithm seed reproducibility. Existing fixtures remain unchanged. Stage
and validate all six outputs under cooperating writer locks; compensate failures.

## 2026-11-16: Stable result file reads

Fence contained evidence and JSONL reads against in-place changes; retain opened
old generations on atomic pathname replacement. Synthetic mutation regressions
cover patch summaries, copies, bundle publication and registry admission.

## 2026-11-16: Coherent registry source admission

Read each import directory as one descriptor-bound generation; preserve validated
sidecar snapshots through the DB write. Refuse concurrent directory/sidecar
changes during admission, with fixture-only rollback and exchange regressions.

## 2026-11-16: Durable artifact acknowledgement

Sync admitted publication directories after replacing reporter/context artifacts.
Expose visible-but-uncertain durability failures without rolling back evidence;
shared workspace/log callers retain the same distinction. Synthetic file/directory
sync fault tests cover reporter artifacts, context and workspace replacements.

## 2026-11-16 — Example workspace publication (B07)

Pre-encoded batch replacement and descriptor-bound publication now protect the
OpenAI, Pi and local model-call examples. Offline surrogate, failure, mode,
hardlink and substitution regressions cover the boundary. No live calls.

## 2026-11-16 — Example HTTP envelope (B08)

Bounded actual-byte reads and shared response deadlines replace unbounded reads.
All redirects are refused. Offline counting, drip and two-origin tests cover it.

## 2026-11-16 — Unambiguous complete example replies (B09)

Unique JSON members now gate example controls. OpenAI edit publication requires
a completed stop outcome and a matching explicit model, without upstream errors.
Duplicate, depth and completion regressions run entirely offline.

## 2026-11-16 — Private durable example evidence (B10)

Removed raw remote/agent failure text from example diagnostics and restricted
finish-reason labels. Owned, atomic 0600 telemetry publication now spans the
external call, with failure, substitution and privacy sentinel regressions.

## 2026-11-16 — Bounded example acquisition (B11)

Context reads now admit stable regular UTF-8 files under a byte ceiling. Pi
streams bounded contained CSV previews and caps aggregate editable context.
FIFO, symlink, rewrite, aggregate and counting-reader regressions are synthetic.

## 2026-11-16 — Owned example agent transport (B12)

Codex prompts now travel only on bounded stdin; Pi and Codex share finite output
capture and group retirement with the leader held until final signaling. Fake
executables cover large prompts, short writes, output overflow, pipe descendants,
timeout, signals and prompt staging cleanup. No real agent/model was invoked.

Publication follow-up: retain the staged inode descriptor through replacement,
refuse rollback over a newer concurrent leaf, and preserve original backup stages
when rollback cannot safely restore them. A deterministic substitution test
reproduced the prior misidentification before the fix.

## 2026-11-17 — Example child acquisition ownership (round 124 B10, S21)

Established cleanup before child acquisition and installed deferred cancellation
handlers before launch. Cancellation observed before launch prevents it; during
Popen it waits for the owned handle, then retires/reaps exactly once. Handler
setup and launch failures restore caller dispositions. Synthetic signal barriers
and an immediate post-acquisition trace interruption reproduce the old leaks.

## 2026-11-17 — Confirm example group retirement (round 124 B10, S22)

Denied group signalling no longer implies successful retirement. Public psutil
and OS group observations must confirm stable zombie-only membership including
the unreaped leader within 4096 entries and 0.1 seconds per check; absent groups
remain supported. Live, changing, unreadable or incomplete groups fail closed.
TERM, grace, KILL and reap are independent attempts retaining the first error;
fixed notes/warnings report uncertainty without raw process diagnostics. Stream
closure and signal restoration also proceed independently. No failure retries a
group signal after reaping. Deterministic denied-signal, membership-change and
cleanup-fault tests use only synthetic processes and seams. Restricted sandboxes
that deny both group signals and membership inspection cannot validate successful
example cleanup; the ordinary synthetic-executable tests require an unrestricted
local rerun in that case.

## 2026-11-17 — Private Ollama result endpoints (round 131 B07, S14)

Ollama now publishes only resolved origin/path endpoint identity and fixed
transport error categories. Userinfo, query and fragment stay transport-only;
existing transport URL resolution is unchanged. Synthetic MockTransport tests
cover IPv6/ports, base/full paths, success and transport failures through the
AdapterResult, reporter, report and isolated registry import. Existing artifacts
are not rewritten and raw response diagnostics remain private. No live model
or real registry was used.

## 2026-11-17 — Isolate core client cleanup (round 131 B07, S15)

Each core HTTP client is closed once without letting ordinary cleanup faults
replace the primary request/parse/HTTP/incomplete-stream outcome. A cleanup-only
fault becomes a fixed failed result with no output/token/rate/TTFT credit,
retaining raw evidence and wall time. Tests inject OSError and RuntimeError
through HTTPX transport close after success and each failure category, including
mid-stream read failure, and record a second successful case. No live model
calls or automatic retries were introduced.

## 2026-11-19 — Benchmark evidence and result artifacts (round 149 B27)

Repo-task reports use the former and current paths of a Git rename to determine
whether it touched source. The reporter encodes measured rows as strict JSON
before opening `run.jsonl` for append. Nonfinite optional timing, token, and
resource fields become `null`. Nonfinite wall time, scoring and backend values
fail encoding while preserving previous rows. The regressions use a disposable
Git repository and synthetic measurements.

## 2026-11-30 — Product-offer pilot tooling (round 237)

Amazon–Google analysis validates binary labels before reporting metrics and uses
finite positive prices for price coverage and ranking. The pilot baseline skips
disjoint title pairs at positive thresholds and shares similarity evaluations
across the threshold sweep. The standalone viewer supports large price
populations and pages results in groups of up to 100 offers. The scraper
validates a staged CSV before replacement and applies a 4 MiB response limit
before HTML decoding. Regressions use synthetic inputs.
