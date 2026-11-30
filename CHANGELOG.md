# Changelog

All notable changes to this project are documented in this file.
This changelog follows Keep a Changelog and Semantic Versioning.

## [Unreleased]

### Docs
- [testing] The T8 acceptance lane gains a DOM-channel bootstrap fallback for the dedicated automation session: when the headless login session cannot confirm a native panel at all (no key window for synthetic keys, browser rows AX-invisible, sidebar rows icon-only - probes 27-31), the lane types the fixture path into the wizard over the app's embedded WDIO server and advances it to project creation, so all seven picker controls get their full arrival/memory/cancel coverage in-session (21 rounds, 0 failed, zero focus events; UI_DEFECTS_MATRIX PK-10..13).
- [testing] The T8 checklist gains the focus-free acceptance option backed by the automation research: background injection into NSOpenPanel is dead on macOS 27.2 (the panel lives in its own XPC process), so full panel coverage without touching the owner's focus runs in a VNC login session of a dedicated user (separate WindowServer) - recipe and gotchas are recorded for the agent driver.
- [testing] The T8 interactive acceptance of the native file pickers ships as a written UAT checklist (pre-flight, per-control protocol, evidence pack, pass criteria, degradation fallbacks), and its interactive scope shrinks to the panel confirm only: probes prove every picker control has a manually-typeable path input, that React inputs accept embedded-WDIO text entry fully in background (zero focus steals), and that plain AXSetValue cannot change them (UI_DEFECTS_MATRIX PK-06..09).
- [ci] The cross-platform bundle smoke (Windows / Linux, issue #164) is hardened into real evidence: sha256 checksums of the staged NSIS / deb / AppImage artifacts are pinned and printed, startup logs are captured and shipped as `rimloc-*-smoke-evidence` artifacts (uploaded even on a red smoke), startup logs must be free of crash markers (panic / missing shared libraries / lost display), and the app must exit gracefully (WM_CLOSE on Windows, SIGTERM on Linux, 10s grace, exit code checked). Rationale and honest coverage limits are documented in docs/development/CI.md.
- [testing] Archive the product acceptance report (P0–P7): route×state×control coverage, pack scenarios B/C, AI success/fail/cancel, in-game Keyed acceptance, honest gaps — with a follow-up addendum marking the a11y fix, AI preview persistence, Gate B status and the refreshed candidate.
- [evidence] The in-game DefInjected direct read is re-proven on the current main head with a live RimWorld 1.6.4871 run: the general `read_def` bridge serves the RimLoc-built DefInjected label (ThingDef) from the live DefDatabase, and the stale "ResearchProjectDef only" claim repeated by the 2026-10-23 acceptance note is retired (docs/development/evidence/in-game-2026-11-20/).
- [support] Hide an unconfigured donation destination from GitHub funding settings, public README and MkDocs pages, and the in-app About screen; align the support-link registry, external URL allowlist and UI tests. Existing active support destinations stay unchanged.
- [automation] Document authorized browser-direct ChatGPT reviewer handoffs and context-safe rollover into new conversations of the existing ChatGPT Project.
- [gui] Present RimLoc as a desktop-first visual RimWorld localization studio in English and Russian onboarding, guides and READMEs; describe the Rust CLI as optional automation rather than the main translation workflow (#93)
- [ai] Document the current no-API Chat Batch and connection-test capabilities separately from the planned direct AI Translation workspace, including official OSS ChatGPT-plan authorization, API keys and local models (#93)

### Security
- [gui] The Source Inspector XML preview resolves source paths through layered containment: absolute paths and `..` traversal are refused, a symlinked final component is rejected without following it, the fully resolved path must stay inside the canonical source root (symlinked ancestor directories pointing outside the tree are refused), and a single file read is capped at 8 MiB before content is pulled into memory. Covered by a negative Rust test matrix (traversal, symlink leaf, symlinked ancestor, missing file, directory, binary sniff, oversize) whose ancestor-escape case is mutation-verified: disabling the canonical containment check turns the test red.
- [deps] The Svelte fallback frontend's dev toolchain moves to vite 7.3.7
- [security] Every broker and profile filesystem entry now validates
- [gui] The Source Inspector shows the FULL source path (mod root + project-relative file) with one-click copy, and an Open-file action that opens the file in the OS default editor after the same session-anchored containment checks as the XML preview (new project_source_reveal command; nothing outside the session source root is ever opened). The context tabs are renamed to self-explanatory labels in both locales (Source / Terms / Source XML / Output XML instead of the terse XML / output.xml).
- [security] Tooling input surfaces are hardened: the evidence generator refuses DTD/entity declarations and oversized About.xml from third-party mods before parsing, the A3 broker journey runs on a fresh per-run mkdtemp profile with validated absolute executable paths instead of a shared predictable directory, and the workflow guard hook validates its state base path before composing state files. its managed root first: the broker server refuses relative, traversal and rootless roots before creating directories, unlinking sockets or binding; the broker client refuses unvalidated profile dirs before any connect or stale-node cleanup; the shared-profile branch passes the same sanitization ladder as the isolated one; the writer-lock probe validates before reading. Negative tests cover each refused shape., the patched release covering the open dev-server advisories (one high, three medium, one low); the production React frontend was already clean and the runtime dependency audit stays at zero.

### Fixed
- [gui] The app stays fully navigable at the minimum window size (980×640): the fixed sidebar scrolls instead of painting its Settings/About links past the window edge, and the workspace page scrolls like every other page so the footer back-navigation is never clipped. Covered by a new narrow-window regression lane with per-surface reachability probes.
- [release] The release guard now fails any macOS .app bundle without a valid bundle-level code signature (Contents/_CodeSignature/CodeResources plus strict validation): every staged RC shipped with only a linker-signed main binary, which triggers the Gatekeeper "damaged" dialog on quarantined downloads; the guard names the one-command ad-hoc fix and the finding is recorded in docs.
- [gui] Source Inspector XML preview works in packaged builds again: the `project_source_xml_preview` command adapter was implemented but never registered, so packaged apps answered "Command not found" when the XML source tab was opened.
- [gui] Workspace layout: the entries pane fills the center column instead of leaving a dead gap to the right of the entry list.
- [gui] The editor textarea no longer clips long translations while typing (minimum editor height raised).
- [gui] AI Translate mode labels follow the UI locale again: the locale was read through a dictionary key that always returned its own name, so Russian-language users saw English mode labels.
- [test] The XML-preview runtime verification spec is portable: the fixture mod is generated in a per-run temp directory, the application under test comes from an environment variable, and cleanup is unconditional.
- [test] A registration-parity test reads the compiled main.rs
- [gui] The automatic-translation mode now says up front that a direct API provider call needs a key and links straight to the Providers screen, instead of surfacing the fact only as a runtime failure.
- [release] Release-candidate bundles of all three platforms are hashed and staged from the merged mainline CI: macOS dmg and app, Windows installer, Linux deb and AppImage, each with its SHA256 recorded in the machine-readable release state; the CI-built macOS app passes a launch smoke in an isolated profile.
- [test] Issue #2 scenarios B and C are proven end to end: a standalone translation pack without any
  original mod opens as an editable project (wizard with the pack language as source, strings from
  Keyed and DefInjected render, edits persist across reopen, the guarded export writes the edited
  pack to disk), and attaching the original mod later works through the Existing screen with the
  pack translations landing in the original project; the import contract (language folder, not
  pack root) is exercised through its typed violation.
- [test] The oracle reached 46/51 = 90.2% verified with zero failures: the TM manual-add "defect" turned out to be a runner bug (the free-text locale input silently ignored a select-style setter; the product's quiet no-op on an empty locale masked it), and the lane now matches palette commands in both UI locales.
- [test] The coverage ledger becomes an oracle runner: 51 route×state×control rows each require an observed postcondition after the action (a click without its effect is FAIL, never PASS); measured 43/51 = 84.3% verified, 5 honest skips (native pickers, external links, mock-server-gated AI cases) and 3 real FAILs concentrated in the translation-memory manual-add flow, which is now an open defect instead of a hidden one.
- [test] The coverage runner gained a state-gated pass: with an entry selected in the workspace it activates the context tabs, copy-key, target-locale, the project switcher, the enabled validation report, the diagnostics run and the provider-form probes — coverage rises to 63/94 interactive controls (67%).
- [test] Route×state×control coverage is now measured, not guessed: a packaged-app walk inventories all 16 routes' interactive controls (182 testids, 113 interactive), activates the primary ones screen by screen (62 activated — 54.9%), and classifies every remaining control as by-design out of scope, state-gated or a next-pass candidate; the manifest and JSON evidence ship with the runner.
- [test] Route×state×control coverage is now measured, not guessed
- [gui] The AI translation preview now survives navigation: the job is restored from the backend registry when the user returns to the AI screen, and cleaned up from the tracking storage after accept or cancel. Previously the preview silently disappeared when the user navigated away and back.
- [gui] The AI-screen selects commit their value on keyup and blur: a keyboard selection of the provider instance now enables the Run button exactly like a mouse pick (WKWebView does not dispatch a React-visible change while the user arrows through a closed select, which locked keyboard users out of starting a job).
- [deps] ctutils moves to 0.4.5, covering RUSTSEC-2026-0385 (timing side channel in the const mask generation) — a transitive dependency through the storage stack; cargo-deny advisories stay green with no new ignores.
- [test] The stage-6 journey completes the full success lifecycle on the packaged app — keyboard select enables Run, run against the local mock, preview with (MOCK) translations, accept applies them, and the workspace holds the applied strings — plus the cancel quiescence proof and the honest note that the AI preview does not survive navigation, so a stale accept is unreachable through the GUI (the backend pinned-revision refusal stays covered by the Rust contract tests).
- [test] Gate B verification lane (AI preview persistence, narrow window layout, native picker) added as a starting point; the honest Gate B status documents that AI preview persistence fix is merged, narrow window needs native window API (WDIO viewport is browser-level), and native pickers need AX/System Events automation.
- [test] The AI acceptance lane runs against a local OpenAI-compatible mock server (fixed ports, request counter, delayed-response mode): the cancel journey is proven — one in-flight batch reaches the mock, the job is cancelled, and the request counter stays flat afterwards (no further queued API calls). A real accessibility defect is recorded: after a keyboard selection of the provider instance the Run button stays disabled even though the select holds the right value, so keyboard users cannot start a job; the success path is honestly NOT_TESTED through webdriver until it is fixed.
- [test] The real-game acceptance is re-proven on the release-candidate source: the packaged product exports the canary translation, the live game runs in Russian in its isolated profile, and its active localization database serves the exported strings through the first-party file channel; the source mod stays byte-identical and the translation mod logs zero errors.
- [test] A design-pass capture lane photographs the key screens of the packaged app (wizard steps, workspace with every context tab, all AI modes, export, checks, settings, about) so visual review works from the real artifact; the first pass found no blocking defects, and its one suspicion was dismissed by a programmatic attribute check.: a packaged-app walk inventories all 16 routes' interactive controls (182 testids, 113 interactive), activates the primary ones screen by screen (62 activated — 54.9%), and classifies every remaining control as by-design out of scope, state-gated or a next-pass candidate; the manifest and JSON evidence ship with the runner.
- [test] Stage-2 AI acceptance journey: a provider instance is created through the command palette (key to the OS keychain), the BYO mode lists it, and a run against a deliberately dead endpoint fails closed — zero translated rows, one counted error, a failed row with an empty target; the ChatGPT plan mode stays disabled with its honest note, the local mode offers the local-model provider without starting one, the no-API mode links to the chat batch, and the automatic mode shows the key hint.
- [test] Stage-1 core acceptance journey: one continuous user story on the packaged app — wizard creates the project over a generated fixture mod, two entries (a Def label and a Keyed string) are translated and saved, the project is reopened through the Projects screen with both translations persisted, the checks screen runs, the output XML tab shows the translated content, and the export writes a verified translation-mod tree (About + Languages/Russian DefInjected + Keyed) with the translated strings asserted on disk. via include_str! and requires every binding contract command to appear in each generate_handler! block, so an implemented-but-unregistered adapter fails the suite instead of reaching packaged builds. The React CI job now runs the vitest unit suites (25 tests) next to typecheck and build.

### Fixed
- [gui] Draft autosave is now durable and locale-safe: unsaved editor work survives language switches, project switches inside the autosave debounce, app restarts and restore-vs-save races; a failed deletion holds an honest error instead of a false saved state, and Retry re-issues exactly that deletion. Drafts live in a sidecar store next to the managed project; the deletions and saves are merge-based, so partial writes never drop unrelated keys. The desktop adapter now also exposes the draft commands (they were missing from every packaged build before).
- [gui] Workspace entries are addressed by the full structural identity (kind + def type + key): two Def types sharing one serialization key no longer collapse into one row, and each keeps its own draft, translation and findings. Rows with a shared key are labelled with their def type.
- [store] An unreadable drafts sidecar refuses overwrites instead of replacing bytes that could not be backed up.

### Internal
- [test] Native WDIO lane on the automation-React surface (six phases: collision rows, restart restore, strict per-Def XML export, fast navigation, read-only-root error handling, unsaved-draft restart on a non-default locale) and four store-level regression suites (restore race, gate token binding, deletion acknowledgement, cross-project clear routing).
- [release] The machine-readable release state and the acceptance manifest now describe the current merged candidate, its verified gates and the honestly open product stages; the superseded draft-safety snapshot is kept only as a historical record.
### Internal
- [repository] Enforce public Git metadata hygiene for commit subjects, branches, pull-request titles, release titles and new changelog entries; private automation terminology stays in engineering notes rather than public history.
- [vendor/codeql] Remove the unused vendored GLib patch and stale disabled-workflow injection that polluted Rust CodeQL extraction; active wry/tao patches are unchanged (#84)
- [ci/llm] Harden provider feature-matrix builds and CodeQL vendor scoping so keychain-only Tauri coverage compiles and patched upstream dependencies are not treated as RimLoc-owned sources (#83)

### Fixed
- [gui] Workspace now displays translations applied through the folder-contract locale forms (chat-batch, existing import, provider translate) on a fresh open: the entry mapper matches both the registry id form (`ru`) and the strict language-folder form (`Russian`, P1-2) that every contract write path persists. The manual-edit apply path now persists the folder form too, so the translation corpus no longer splits into a dead locale that the file and TM could see but the workspace could not. Caught by the new chat-batch E2E (full UI cycle: select → create → export prompt → strict import → preview → apply → workspace), which now gates this seam; the multi-target spec was rewritten self-contained (commit → display → uk isolation → round-trip) on the same path.
- [cli] `export-po --game-version` on LoadFolders mods: the version view now uses the modview effective view (Gate H semantics, root dir first), so root-hosted `Languages/Keyed` are no longer lost when a version folder has no Languages of its own (HugsLib: 1 → 76 msgid). Regression test `export_po_game_version_loadfolders_keeps_root_keyed`.
- [cli] `scan` on plain version-folder mods (native `1.0`–`1.6` dirs, no LoadFolders): entries defined in several versions now resolve to the NEWEST defining version (per-key newest-wins, game-version request takes priority); default scan no longer loses root-hosted `Languages/Keyed` (VE Framework: 143 → 736 entries, 0 stale values).
- [cli] `build-mod --skip-empty`: untranslated keys (empty msgstr / empty source) are omitted from the built translation instead of being written as empty elements. Default behavior is unchanged.
- [parsers-xml] Keyed values are now the exact file text minus its indentation: leading whitespace, trailing whitespace and the common indent of continuation lines are trimmed, so export → import round-trips no longer shift inline formatting or inject phantom line breaks (edge-trim).
- [gui] UI-language honesty pass: command-palette labels resolve through i18n (previously hardcoded Russian literals), LM errors surface as codes mapped via i18n, visible locales follow the target locale instead of a hardcoded ru/Russian pair, focus returns to the opener when the palette closes, and the dead workspace version selector is removed. Language-folder calls send a strict `Languages/<folder>` form (`folderForm`) so builtin pack names survive contract calls (`project_export`/`project_build_mod`/`project_import_existing`).
- [cli] Windows start-up crash: the CLI died with `STATUS_STACK_OVERFLOW` (0xC00000FD) on every command — including `--help` — because clap's generated matcher for the 25-variant command enum needs a single ~2 MB stack frame that never fits the 1 MB Windows main-thread stack. Commands are split into six `flatten` groups (Build / ScanValidate / LearnAnnotate / Maintain / Transfer / Analyze) with byte-identical help output; a regression test boots the parser on a 1 MB thread.

### Added
- [cli] `scan --active-mods <packageIds>`: conditional LoadFolders branches (`IfModActive` / `IfModActiveAll` / `IfModNotActive`) now resolve against the active-mod context (RimTransAI parity) — satisfied branches join the effective view with per-unit `conditional=true` provenance, unsatisfied branches are excluded; without the flag nothing is guessed: the view stays potential and every unresolved condition is reported as a typed warning with a localized `--active-mods` hint.
- [services/gui] Chat-batch translation workflow (external AI without an API key): select untranslated entries in the GUI, export a structured prompt, paste the assistant's reply back. Imports are all-or-nothing (a malformed, unknown, duplicate or empty line refuses the whole batch); a batch pins entry identities at creation and refuses stale imports after revision or source drift (re-export is the recovery path); applied batches go through the canonical session apply with `ApplyOrigin::Import` provenance, so machine-written translations never land as human work. Route `#/chatbatch`, palette command, status badge with live drift verdict, i18n RU/EN.
- [parsers-xml] Defs dictionary audit on the Vanilla Expanded Framework corpus: +13 field pairs (126→139) and +1 def type (`KeyBindingDef`, 49→50), every addition player-visible and corpus-proven (work-bubble verb/gerund, mental-state inspect lines and letters, incident labels, stat format strings, key-binding labels); a silent duplicate-key defect in the dictionary (HediffDef/JobDef/ThoughtDef losing label/labelNoun/description) is fixed. Six reflection candidates are documented as refusals with reasons; the Mono.Cecil reflection adapter is rejected on evidence (the corpus holds no DLL-only translatable units) — dictionary + corpus stays the proven channel.
- [cli] `provider-test` command: a real one-round-trip probe of the configured provider (endpoint reachability, auth, model availability) with script-friendly exit codes; the output reports provider/model/endpoint only, never key material. The translate engine retries transient provider failures with backoff and honors `Retry-After` on rate limits (bounded by the existing retry cap); deterministic client errors fail fast instead of being retried.
- [cli] `build-mod` accepts `--from-root` as an alternative to `--po` (exactly one of the two is required): a mod translation can be built straight from an existing `Languages` tree without a PO intermediate.
- [gui] Language Manager: registry search (locale id / display name / native name) and inline rename for user languages — the locale id and RimWorld folder stay immutable; the command palette gains per-language target-switch commands and an "open project" jump, rendered only while a project is open.
- [cli] Canonical `translate` apply path: a session applies translations through the canonical seam with no PO intermediate — `--out-json` writes a structured apply report, `--emit-po`/`--managed-root` remain for PO interop. Batch provenance rides the apply contract (`ApplyOrigin`, CLI translates claim `Origin::Llm`), so machine-written batches never land as human work in the durable canonical state.
- [gui] Live version-compare screen: two mod roots are diffed read-only through the same services scan pipeline as the CLI (`contract_version_diff`, capability `VersionDiff`), classified new / missing / changed / unchanged with the carrying file per side; counts are exact and the entry list is capped at 200 with an honest truncation flag.
- [gui] Agent automation layer (owner mandate): `RIMLOC_AUTOMATION=1` opts the app out of App Nap and deterministically activates the macOS accessibility server in any build profile, so an external System Events driver can drive the app; `RIMLOC_TRACE=1` appends a JSONL action trace of contract commands (name, duration, ok/error) to the app-data logs. Both default to off with zero behavior change.
- [testlab] `auto_install.py`: agent-grade install/run/stop of the app into /Applications without DMG or Finder dialogs (atomic staging swap, one updated copy, quarantine stripped, trash-safe uninstall).
- [gui] Home redesign (designer-system variant from the five-lens skill jury), recents meta `v/r/#id`, live-transport chip, and a wizard-tour entry button; UI bugfix waves 1-2 (3 high, 11 medium, low-pack) from the autonomous 21-screen AX audit.
- [gui] Native folder picker on the create panel and on every output-path field (build/export/diagnostics): paths are chosen through the OS dialog instead of being typed by hand; cancelling is silent, errors are visible.
- [gui] Full mod-package build from the GUI (`project_build_mod`): a drop-in `ModMetaData` About plus Languages, the same guards as export (absolute-path refusal, source-tree containment, symlink aliasing, case-collision and control-char checks) — the result folder can be dropped into RimWorld Mods without the CLI.
- [gui] "Translate RimLoc" beta card: opens the app's own UI catalog (~1.2k messages) as an ORDINARY translation project through the standard create flow; a repeat click reopens the existing catalog project instead of duplicating it.
- [gui] Language pack preview (dev panel): data-only packs load through a strict schema (unknown ids, duplicate ids, placeholder mismatches and oversized values are refused whole), preview is in-memory and reversible, missing messages fall back to the built-in locale.
- [i18n] Deterministic build-time JSON bridge for the UI catalog (one authority: TS dictionaries are hand-edited, JSON is generated and drift-guarded by tests).
- [scripts] Offline contribution bundle: `build:contribution` (READY / PARTIAL-BUT-VALID / NEEDS-FIXES gate, sanitizer, secret scan) and `apply:contribution` (surgical apply onto the authoritative dictionaries with dry-run, stale-catalog gate and base-value conflict protection — a manual dictionary edit can never be silently overwritten).
- [services] First-party UI-catalog source adapter: a directory containing `catalog.en.json` opens as a normal project (Keyed-kind entries with `ui-catalog` provenance); the catalog participates in M3 source-drift; DefInjected machinery never touches application messages.
- [gui] Live Validate, Export and Diagnostics panels: translations can be validated, written into the mod tree and diagnosed directly from the GUI, through the same guarded pipeline as the CLI; problems appear as error/warning badges on the affected entries.
- [gui] Guided onboarding: a first-run tour over the real workspace plus a built-in demo project to explore without touching your mods.
- [gui] The app now shows which live backend features the current project actually supports and gates the rest, instead of offering buttons that dead-end.
- [gui] New projects pin the RimWorld game version they were created for.
- [services] Binding seam, first slice (lead 033): framework-neutral `contract` module (UI_CONTRACT_VERSION, typed DTOs — snapshot/summary/apply-intents/intents, ContractError with stable snake_case codes, honest capability report) and `session` module (opaque durable projectId, session epoch, durable revision in the same atomic record, per-project serialized apply-intents with identity/eligibility resolution, persist-before-ack, save_failed dirty semantics, external-change content-hash detection, cancel-next, restart recovery). Intents carry full structural SourceEntryIds — the UI never sends a whole Project.
- [services/store] Additive binding envelope in the v2 container: optional project_id/revision/display_name ride the same atomic record; bare saves stay legacy-shaped and old files load unchanged.
- [domain/services] Identity fix (pre-freeze blocker): `SourceEntryId` carries an optional def-type discriminator (participates in equality/order/hash). Two def types sharing one `{defName}.{field}` key are two distinct entries end-to-end — build, scoped pack/PO import, save/reload, native output in separate DefInjected catalogs, and full-identity source-change detection. Keyed stays unscoped; unknown types stay `None` (never a guessed "Misc").
- [services/project_store] Project container v2 with typed migration: v1 files load compatibly (discriminator derived only from unanimous evidence — TKey metadata, consistent contexts, or the legacy canonical DefInjected path); collapsed v1 collisions and contradictory evidence are REJECTED with typed actionable diagnostics and untouched bytes; v2 files are validated for identity uniqueness, translation-reference integrity and (identity, locale) slot uniqueness; save validates before writing, so an unloadable state can never replace the last good file.
- [core/services] Per-entry source provenance (pre-freeze, Source Inspector mandate): `TransUnit` gains `src` (real effective source file + parser-guaranteed line for Defs-derived units whose `path` is the canonical output path), `selected_by` (winner reason stamped at the scan decision point: first-file-wins / keyed-last-wins / keyed-first-in-file / definjected-setoradd / tkey-last-assignment / patch-applied) and `conditional` (unit from an `IfModActive` LoadFolders dir); canonical `SourceContext` now points at the real source file, and `SourceProvenance.selected_by` / `conditional_branch` are filled per entry.
- [parsers-xml] `TKeyMeta.locations`: real per-node source locations of same-file shared TKey identities (Primary + Other usages, Source Inspector §14), captured in the same parser pass; the canonical bridge emits the Primary (effective last assignment) plus earlier nodes as contexts.
- [services/scan] `scan_units_effective_full` / `scan_units_with_defs_and_dict_full` / `scan_units_effective_view`: the single scan pipeline also surfaces the real patch report and the resolved mod view; LoadFolders first-registration semantics now hold ACROSS content dirs (view order decides, not path sort); version-only layouts go through the same version resolver.
- [services/scan] `retain_source_language_units`: the canonical project never treats a foreign target pack (Languages/<other>) as English source — even for target-only or TKey-only mods.
- [gui] Source Inspector (W7, mock scope): SOURCE tab with effective location, nullable line/column, provenance "why" facts, primary + other usages, read-only viewer with search/folding/copy, advanced source browser with ACTIVE/shadowed candidates, compare source/translation/generated, context menu and palette actions, external-editor launch plan (structural argv, demo only — no editor is launched and no files are touched).
- [parsers-xml] Normalize nested DefInjected dotted keys by dropping leading def type segment when it matches the file's DefInjected/<DefType> folder; preserves mixed types and flat keys.
- [parsers-xml] Extended Defs DSL: multiple attribute predicates (name[@a=v&@b=w]) and indexed selection (name[2], name[#2], name[index=2]).
- [cli/scan] New `--fuzzy` flag to include heuristic string fields from Defs not covered by dicts (RIMLOC_FUZZY=1).
- [services] Merge Keyed service: merges English→target Keyed with EN: comments and UNUSED block.
- [cli] `merge-keyed` command to run the above.
- [cli] `coverage` command to report translated/missing counts (text/json).
- [export/import-xliff] Minimal XLIFF 1.2 exporter/importer crates and CLI (`export-xliff`, `import-xliff`).
- [cli/doctor] New `doctor` command: environment diagnostics (RimWorld install, version, mod dirs, provider configuration presence, output writability) with OK/WARNING/ERROR/NOT CHECKED statuses, remediation hints and `--format json`.
- [cli/validate] New `--support-bundle <OUT_DIR>` flag: captures the actual validation results into a sanitized support bundle (report.md, diagnostics.json, sanitized environment.json, sha256 manifest) for root-cause diagnosis; a run with issues is preserved as a failed operation.
- [cli/validate] Typed `severity` (error/warning/info) on every validation finding: only errors fail the run (warnings/info stay successful while preserved in output and support bundles); additive `severity` field in the `--format json` output.
- [services] Support-bundle API (`collect_support_bundle*`): secret-aware sanitizer with Included/Redacted/Excluded preview (credentials, tokens, home paths, env allowlist), structured operation log with operation IDs and causal error chains, output boundary guards against writing into read-only source trees.
- [services] Symlink-safe atomic writes: staging files are created with unique names via `create_new` (a pre-planted temp symlink can no longer be truncated), so user and game files cannot be overwritten through temp paths.
- [gui/tauri] Backend commands to load/list dynamic parser plugins (for future UI hookup).
- [parsers-xml] New `read_keyed_file_map(_with_comments)` API: robust Keyed reader with `<li>`/`<LineBreak/>`/CDATA and optional EN: comment override.
- [export-po] Translation Memory prefill: `--tm-root` to prefill msgstr and mark entries as `fuzzy` (#PR)
- [cli] Localized help for `--tm-root` and TM coverage summary in export output (#PR)
- [cli] New `diff-xml` command: compares source vs translation presence and, with a baseline PO, detects changed source strings; supports text/json and writing ChangedData.txt/TranslationData.txt/ModData.txt (#PR)
- [cli] New `annotate` command: add/remove source-text comments in translation XML; supports dry-run and backups (#PR)
- [cli] New `xml-health` command: scans XML files under Languages/ for structural/read errors (text/json) (#PR)
- [cli] New `init` command: generate translation skeleton under `Languages/<target>` with empty values (text/dry-run/overwrite) (#PR)
- [services/plugins] Built-in ModSettingsFramework plugin: extracts `<id>` label/tooltip from `Patches/` operations into Keyed units (#PR)
- [gui] Scan table: toggle to show only entries from `Patches/` (#PR)
- [gui] Preview TM: load Baseline PO + TM folders, show suggestion and quick insert into target field (#PR)
- [plugins] JSON/YAML keyed scanners: flatten string/object/array-of-strings into dotted keys (#PR)
 - [cli/scan] Flags for PatchOperations/plugins: `--with-patches`, `--patch-min-len`, `--patch-strict-xpath`, and `--with-plugins` (#PR)
 - [cli] New `learn-defs` and `learn-keyed` commands: suggest DefInjected fields and Keyed keys; produce learned datasets/reports (#PR)
 - [cli] New `morph` command: generate Case/Plural/Gender via Morpher API or local pymorphy2; supports filters/limits/timeouts and caching (#PR)
 - [cli] New `schema` command: dump JSON Schemas for domain types (#PR)
 - [gui] New panels: Learn DefInjected, Learn Keyed, Learn Patches, Morph, and JSON Schemas (#PR)
 - [gui] Structured log viewer with filters (source/level/text) and JSONL export; Debug Console replaces legacy modal (#PR)
 - [tauri] Backend commands: `validate_po_gui`, `learn_patches_cmd`; expose CLI i18n to GUI (#PR)

### Changed
- [gui] Project state is tracked honestly: external changes to project files are detected, unsaved drafts survive a refresh and the data-mode badge reflects the real state of a live project.
- [services/scan] Optionally merge fuzzy candidates; deterministic sort preserved.
- [cli/scan] `--lang` now filters the scan to a single `Languages/<dir>` (English additionally includes Defs-derived strings); previously the flag only affected the CSV column, so mods with several language folders produced mixed, colliding results.
- [cli/validate] Per-row validation now targets the translation (`--lang-dir`, `--lang`, or config `target_lang`) instead of silently validating the English source picked up from config defaults.
- [parsers-xml] Support path markers in dict (`li{h}`) to hint pseudo-handles for list segments; markers are ignored during value traversal and stripped from produced keys (#PR)
- [services/learn] Generate EN: comments alongside suggested DefInjected entries to help translators (#PR)
- [parsers-xml/assets] Expand `defs_fields.json` with common fields from Core/popular mods; add handle-hinted list paths (e.g., `ingredients.li{h}.label`, `degreeDatas.li{h}.description`, `SoundDef.subSounds.li{h}.name`) (#PR)
 - [parsers-xml] Defs DSL: support simple attribute predicates in selectors (e.g., `node[@attr='value']`) (#PR)
- [cli/scan] Add `--no-inherit` to disable ParentName inheritance when scanning Defs (for strict modes) (#PR)
- [parsers-xml] Parallelize Keyed/DefInjected scan (env `RIMLOC_PARALLEL=1` or `--parallel`); deterministic order preserved (#PR)
 - [parsers-xml] Parallelize Defs scan when `RIMLOC_PARALLEL=1` (deterministic order preserved) (#PR)
- [validate] Report cross-file duplicates as `duplicate-global` with file list summary (#PR)
- [validate] Warn on invisible/bi-di control characters in values (e.g., ZWSP/LRM/RLM/RLO/FSI) (#PR)
 - [cli/scan] Experimental: treat nested keyed elements as dotted keys via `--keyed-nested` (#PR)
 - [gui/ux] Quality-of-life: default export path, single‑file import output picker, auto‑fill paths and sane defaults on root change; layout tweaks (grid 260px) (#PR)
 - [gui/i18n] Remove hardcoded UI strings; centralize i18n (EN/RU) and add simple i18n linter; localize placeholders and common labels (#PR)
 - [gui/tauri] Validate/Diff panels support extended inputs (`defs_dict`, `defs_type_schema`, extra fields); mirror CLI outputs and report saving (#PR)

### Fixed
- [contribution] Safety hardening confirmed by an independent review: stale bundles can no longer overwrite fresh manual edits (mandatory `base_value` with value-conflict refusal); prototype-property ids (`constructor`, `__proto__`) are machine-refused instead of crashing; secret-like contributor metadata blocks the bundle; duplicate ids are refused instead of last-write-wins.
- [gui] Honesty wave: fake-success statuses replaced with honest "not wired in this build" notices (update check, rescan, log/config buttons, provider connectivity, demo build actions); the review overview in live mode now computes from the real snapshot and marks non-computable dimensions as dashes instead of plausible zeros; the logs hint shows the real per-OS path.
- [gui/legacy] Legacy write commands refuse CWD-relative output paths (previously wrote silently relative to the app's working directory); `apply_translation` gained the locale form guard.

- [gui/tauri] LEGACY surface (`RIMLOC_LEGACY_COMMANDS=1`, operator opt-in) no longer writes to caller-RELATIVE paths that silently landed relative to the process working directory: `merge_keyed_gui`, `export_xliff_gui`, `import_xliff_gui`, `dump_schemas` and `learn_patches_cmd` now require absolute out paths with an explicit error instead (same form policy as the contract surface). Legacy `apply_translation` validates the language-folder form of `lang_dir` before joining it into the output path, so traversal or absolute values can no longer escape the mod tree.
- [release] Workspace MSRV declaration corrected from `1.70` (false — it predated `is_multiple_of` 1.87 and dependency floors up to 1.89) to `1.89` in every crate manifest; tested toolchain is `1.96.0`.
- [gui/services] Contract export and diagnostics refuse a RELATIVE output directory with a typed `invalid_output_path` error before anything is written (a relative path silently landed relative to the app's working directory); the GUI out-dir fields now start empty with an absolute-path hint instead of pre-filling a decorative `…/RimLoc-Export/…` literal, and the run buttons stay disabled until the path is absolute.
- [cli] Language-folder flags (`init --lang-dir`, `import-po --lang-dir`, `build-mod --lang`, `merge-keyed`, `morph`) reject absolute paths and `..` values that would write outside the mod folder.
- [scan] A mod's LoadFolders entries can no longer make RimLoc scan directories outside the mod root (absolute paths and `..` are refused).
- [export] Control characters that XML 1.0 forbids are refused when applying or exporting, instead of producing files the game silently drops; a byte-level check guards every written `.xml`.
- [export] About.xml is written safely: fields are escaped and the packageId becomes a clean lowercase slug, so mod folders with `&`, `<` or non-Latin names no longer break the game's mod parsing.
- [gui] A session now survives an app restart with its source mod folder intact — previously export and diagnostics refused until the project was re-created.
- [cli] `scan` and `validate` fail with a clear message when `--root` points to a missing folder, instead of quietly returning an empty success.
- [gui] Corrupt project files are reported as unopenable (with a reason) instead of silently disappearing, and project-list errors are visible instead of looking like "no projects yet".
- [validate] Invisible or bi-directional control characters in translation keys now raise a warning (previously only values were checked).
- [services/project] Pack/PO import matching is scope-aware (kind + def type from the pack's own folder); a Keyed line now imports as the Keyed entry, and alias/TKey-suffix proofs never cross kinds or def types. `detect_source_changes` compares full identities and keeps the RESOLVED version on rescanned entries.
- [parsers-xml] TKey duplicate rejection is def-type-scoped: two def types sharing defName+TKey are distinct identities, not duplicates.
- [services/scan] DefInjected precedence is def-type-scoped: two def types sharing `{defName}.{field}` no longer destroy each other at unit level (canonical kind+key collapse stays a documented limitation).
- [services/scan] LoadFolders effective scan no longer drops same-file Keyed duplicates (kept as Gate H diagnostics / Overridden contexts).
- [services/project] `build_project` no longer fakes patch coverage from "a Patches dir exists" and no longer asserts EXACT with unresolved `IfModActive` dirs or partial patch coverage; `version_selected` records the resolved, not the requested, version.
- [gui/security] Hardened the Tauri trust boundary: Content-Security-Policy replaces `csp: null`; arbitrary file writes (`save_text_file`, diagnostics out-path) now go through a native save dialog opened on the Rust side; dynamic plugin loading is opt-in via `~/.rimloc/plugins-allow.json`; `open_path` uses the platform open API instead of a shell interpreter; removed the unused shell plugin and asset protocol.
- [services/lang-update] Fixed zip-slip: archive entry names are sanitized before extraction (rejects `..`, absolute paths, backslashes); malformed archives return an error instead of panicking.
- [services/validate] `duplicate-global` no longer reports the same key in different language folders (a translated Def is not a duplicate); duplicates are scoped per language folder.
- [services/validate] `coverage` and cross-language checks accept full paths for language directory arguments (previously compared against bare folder names, so coverage always reported 0).
- [cli/i18n] Removed duplicate Fluent key `diffxml-summary` that logged an ERROR on every CLI launch.
- [repo] Added a CI workflow running fmt, clippy (-D warnings), workspace tests on Linux/macOS/Windows, a Tauri GUI build, and cargo-deny; license fields added to crates missing them; deny.toml with advisories/license policy (transitive unmaintained deps pinned by tauri documented as ignored).
- [parsers-xml] Handle self-closing keyed XML elements correctly (#PR)
- [services] diff-xml baseline: honor msgctxt key extraction when computing changed entries (#PR)
- [parsers-xml] Aggregate <li> list items and <LineBreak/> into a single value for LanguageData keys; improves DefInjected/Keyed lists handling (#PR)
- [services/merge-keyed] Read <li> and <LineBreak/> correctly when merging English→target; preserves multi-line values and list semantics (#PR)
- [parsers-xml] Resolve Defs inheritance across files via Name/ParentName (fallback to defName), respect Inherit="false"; improves DefInjected candidates discovery (#PR)
 - [cli/logging] Validate `RIMLOC_LOG_DIR` against traversal/absolute paths; reject unsafe values (#PR)
 - [gui] Lang update: resolve macOS .app bundle to `Resources`; enforce Accept: zip and header check for downloads (#PR)
 - [gui/frontend] Use backend `open_path` to avoid plugin-shell URL regex warnings; fix save-report wrappers (#PR)

### Docs
- [ci/docs] Codecov policy is locked to `main` after successful default-branch Rust and desktop coverage baselines, preventing pull requests from weakening their own coverage policy. (#76)
- Repository docs and quality infrastructure refreshed for the current pre-beta architecture: canonical EN/RU MkDocs guidance, hardened CI/release workflows, Codecov baseline, dependency review, CodeQL/Dependabot path fixes, and contributor/security policies (#70).
- Release-candidate docs: RELEASE_READINESS_REPORT (gate matrix, honest limitations, owner gates), BETA_TEST_CHECKLIST for testers, REVIEW_SCREEN_MAP for GUI review.
- README: honest project status, screenshots section and a GUI build guide; real GUI screenshots added.
- AGENTS: add rule to reply in Russian when addressed in Russian (#PR)
- README: replace AGENTS.md link with CONTRIBUTING.md (#PR)
- AGENTS: make commit via scripts/agent-commit.sh a mandatory finish step for agents (#PR)
- AGENTS: explicitly allow using GH_TOKEN/GITHUB_TOKEN when provided by the user, with safety rules (#PR)
- AGENTS: add final guard step with scripts/agent-ensure-commit.sh (#PR)
 - [docs/schemas] Refresh generated JSON Schemas via `rimloc-cli schema`; document `out_dir` in configuration guide (#PR)
 - [docs/gui] Expand GUI guide with Morph and Tools (schemas) sections (#PR)

### Internal
- [gui/i18n] Build-time JSON bridge for the self-localization foundation: `npm run export:catalog` deterministically exports the UI catalog (`src/i18n/{en,ru}.ts`) into committed versioned JSON (`src/i18n/generated/catalog.{en,ru,meta}.json`, schema_version 1, git-revision provenance, `{name}` placeholder contract); drift-guard tests keep TS as the single hand-edited authority. See `docs/development/SELFLOC_BRIDGE.md`.

### Security
- [import-po] Hostile `#:` location references in PO files (absolute paths or `..` components, e.g. `Languages/Russian/../../../evil.xml`) are refused as typed errors on import instead of writing outside the mod tree; adversarial coverage in `write_guard_adversarial`.
- [deps] `lru` bumped 0.12.5 → 0.18.5 (GHSA-rhfx-m35p-ff5j).
- [build] Removed the dead nested `gui/tauri-app/src-tauri/Cargo.lock` (a stale duplicate lockfile could shadow the workspace lock).

## [0.1.0-alpha.1] - 2025-09-25
### Added
- rimloc-cli initial prerelease: scan, validate, export-po, import-po, build-mod
- i18n (EN/RU), colored logs, JSON output and --quiet mode
- Dev release automation, artifact signing (cosign) and SBOM (Syft)

### Docs
- Install page (EN/RU), Support page with donation options and crypto addresses
- Discord invite and badges

## [0.1.0] - 2025-09-25
### Added
- rimloc-core: TransUnit/PoEntry, minimal PO parser
- rimloc-parsers-xml: scan Keyed XML → TransUnit
- rimloc-export-csv: CSV exporter with optional lang column
- rimloc-export-po: PO exporter with msgctxt and references
- rimloc-import-po: PO reader and LanguageData XML writer
- rimloc-validate: empty/duplicate/placeholder checks
 
<!-- Links -->
[Unreleased]: https://github.com/0-danielviktorovich-0/RimLoc/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/0-danielviktorovich-0/RimLoc/compare/v0.1.0-alpha.1...v0.1.0
[0.1.0-alpha.1]: https://github.com/0-danielviktorovich-0/RimLoc/releases/tag/v0.1.0-alpha.1
