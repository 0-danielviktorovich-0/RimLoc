# UI defects matrix — owner audit Oct-14 items on the integration head

Owner requirement: per-item VERIFIED / PARTIAL / MISSING with evidence, no
generic statuses. Head of record: `feat/integration-rel27` (PR #101),
current lineage (latest UI work head: 30c490a, CI 40/40, 0 alerts).
Native evidence: `RimLoc-evidence/reviewer/2026-10-15-integration-ui-e2e.txt`
(7/7 lane on the packaged automation build) + this file's source anchors.

| ID | Item | Status | Evidence / remaining |
|----|------|--------|----------------------|
| UI-01 | ChatBatch filter row overlap | **VERIFIED FIXED** | base `height:43px` overrode with `height:auto; min-height:43px` (r1-react.css); measured in the native lane: no scrollHeight>clientHeight clipping, no child bottom overflow |
| UI-02 | Desktop Focus/Studio/Overview modes | **VERIFIED FIXED** | three real modes (Studio/Focus/Overview) in the workspace heading: the switch changes the VIEW only — translations, unsaved drafts, selection and locale live in shared state and survive every switch (native lane: draft typed in Studio survives Focus and Overview and returns intact); persisted per app. The reviewer's condition «not decorative» is met by store-backed state + per-mode visibility |
| UI-03 | TRUE collapse (tree / nav / inspector) | **PARTIAL (improved)** | tree: the toggle hides tree CONTENT (items + projections) — verified natively; width-reclaiming panel collapse is a documented library limitation. Inspector: a new toggle button in the entry toolbar hides/shows the editor detail pane — verified natively (lane 11/11). Desktop NAV collapse: VERIFIED (nav toggle hides sidebar and reclaims margin; persisted; lane-tested) |
| UI-04 | Typography scale / density | **VERIFIED** | zoom steps 80/90/100/110/125/150 (ceiling 1.5), persisted + applied at the shell root; **density control closed** (cf47152): comfortable/compact persisted per app, orthogonal to zoom, data-density + CSS variables re-tune row padding/row minimum (the canon r1.css 0,2,0 rule overridden at 0,3,0), the virtualized list re-measures on change; **small-text floor**: every 6–9px font in the canon (94) and 18 inline literals raised to 10px. Native lane 25/25: compact shrinks the rendered rows (bounding boxes), the Settings select reflects the persisted value, the floor holds inside the entry list, the value survives a reload |
| UI-05 | Output XML preview | **VERIFIED FIXED** | `project_output_xml_preview` renders the project through the CANONICAL serializer (`write_rimworld_translation`) into an OS-temp scratch (removed best-effort) and returns the produced XML files in-memory; a fourth editor tab `output.xml` shows the file containing the selected entry for the current folder-form locale (folder-form mismatch found and fixed by the lane); native lane: translate a row via the editor → the output tab shows the DefInjected XML containing the saved translation |
| UI-06 | Scroll & row visibility (прокрутка и видимость строк) | **VERIFIED** | `@tanstack/react-virtual` from day one + scroll-to-selection (identity-keyed) + visible-bounds lane check; forced out-of-viewport scenario queued for the larger corpus |
| UI-07 | Deceptive filter reset | **VERIFIED FIXED** | one explicit clear-all control (search + status + type + file), own label; lane asserts combined-filters → clear → full list restored |
| UI-08 | Scroll-to-selection after filters | **VERIFIED FIXED** | virtualizer `scrollToIndex(selected, auto)` on selection change; lane-verified inside the visible viewport bounds |
| UI-08 | Dark-theme checkboxes/dividers | **VERIFIED** | the deep visual audit lane (ebd0611) walks every surface in BOTH themes with computed facts: WCAG contrast per text element (oklch/color(srgb)/hex parser; hard floor 3.0, zero violations across 630 elements), checkbox visibility/size, row dividers non-transparent, table head-vs-row grid alignment — dark and light identical under the audit |
| UI-09 | Shell, Projects, Settings, About | **VERIFIED** | About redesigned + lane-tested; Settings carries zoom + density (#e3bf600) + system theme (#92); the shell/projects/settings/about visual pass CLOSED by the deep audit lane (ebd0611): no horizontal overflow, the contrast floor holds, all sections render — in both themes |
| UI-13 | Fake file tree | **VERIFIED FIXED (improved)** | dual honest projections plus two-level directory grouping (real dir prefix → file, root files under `·`); per-file filtering lane-tested; a full hierarchical catalog view beyond two levels remains future work |
| UI-14 | Invisible selected editor row | **VERIFIED FIXED** | stored selection wins only while visible, otherwise first visible row; stored key restored on clear; lane-tested |

Other Oct-12 owner defects: single global new-project wizard, split nav and
system theme are present at source (#92-verified by the owner); native
runtime verification for those is queued with the UI-02/03 work.

## Review carry-overs (verdict 2026-10-15, worked 3m23s)

- UI-01 measurements extended to 100% AND 125% app zoom via the live zoom
  event (no reload); RU corpus; window-size and dark-theme sweeps queued.
- UI-07 scenario dirties all four dimensions before the single clear —
  lane-passing.
- UI-14 scenario now hides the selection while OTHER rows stay visible —
  caught and codified the exact banned behavior.
- UI-13 hierarchical directory grouping implemented; deeper catalog
  hierarchy evaluation queued.

## Review carry-overs (verdict Tranche 1, CONDITIONAL_PASS_UI_TRANCHE_1)

- UI-07: status filter now has a stable testid (`ws.filter.issues`) and the
  scenario PROVES all four dimensions are dirty (active classes + search
  value asserted) before the clear.
- UI-14: the scenario explicitly selects Beta, filters to Alpha-only, and
  asserts the three required states (Beta shown → Alpha visible + editor
  follows → clear restores Beta).
- Scroll effect keys on the selected IDENTITY (not just the index); the
  forced out-of-viewport scenario needs the larger corpus fixture — queued.
- Dark visual pass: dark class + surfaces verified natively (lane 14/14);
  deeper contrast/checkbox/table checks queued with UI-09.
- ID-mapping caveat: the original Oct-14 audit file is absent from the
  local inbox; matrix IDs follow the reviewer's Oct-15 references. If the
  original audit re-surfaces, IDs must be reconciled.

| UI-10 | CLI↔GUI parity audit | **VERIFIED** | systematic comparison of all 27 CLI commands against GUI routes — `docs/development/CLI_GUI_PARITY_AUDIT.md`; 11 PARITY, 4 PARTIAL, 7 MISSING (file-format commands), 3 IMPLICIT; PO/XLIFF import/export identified as highest-value gap |
| UI-10 | PO import/export GUI (highest-value gap) | **VERIFIED (PO)** | the project-exchange PO closed the gap natively (9ccfc5e + 6a0d638 + 75f909f): export writes msgid = canonical source text, msgstr = the durable translation, `#:` references = the canonical Languages layout, so the file re-imports losslessly; import/apply rebuild the PO into the canonical tree and feed the SAME analyzer/apply core as the folder pack (conflicts never overwritten, ambiguous never auto-applied, persist-before-ack shared byte-identically through `apply_analyzed_pack`); the Existing screen hosts export + pick/analyze + the shared guarded apply; unit lane 327 green (round trip, apply persists-and-reloads, re-apply classifies as conflict); native lane 24/24 (export → dry-run import against the same project → reusable 0 / conflicts N / apply disabled). **XLIFF 1.2 closed the same way** (c2df726 + 0d798c2): `write_xliff_12_translated` (target = durable translation, note = canonical path), the canonical-tree rebuild feeds the SAME analyzer/apply core, the Existing screen hosts the mirror block; native lane verifies the source/target triples and the identical conflict classification — 24/24. validate-po stays CLI-first |
| UI-11 | Source Discovery | **VERIFIED (Stage A+B)** | Stage A (558a727): read-only full-project source search through the ONE effective scan — every match classified (AlreadyIndexed / DeliberatelyExcluded / OutsideEffectiveView / UnknownEligibility / SuspectedExtractionOmission / ParseFailure / UnsupportedFormat); a raw text match alone is never labeled a defect. Stage B (c4e9bc1 + 9aff9ba): whole-tree per-class counts that survive pagination, a line-ownership discriminator (a NoTranslate field line after an indexed label was misattributed by the start-line partition — the line's own element name is now checked against the hit's key suffix), per-class filter chips with honest counts in the workspace panel, i18n key fix (`suspected_omission` never matched the wire value). Native lane 23/23 on the packaged automation build: the Stage B scenario discovers an inactive 1.5 leftover, a NoTranslate texPath and a parse-error file, filters by class and clears. Unit lane: 12/12 in source_search.rs. Stage C (opt-in inclusion/recovery of out-of-view content) remains future work — a write-path decision, owner-gated by design |

## UI-12 independent acceptance (Issue #7, 2026-10-17) — CLOSED at AA

The first full-scope audit re-ran with the CORRECT WCAG AA thresholds
(4.5:1 normal text, 3.0:1 large text per SC 1.4.3) across the FULL
16-route table in both themes, and the dark theme FAILED honestly:
275 AA violations (dark muted-foreground/primary/info/success tokens
measured 3.1-4.4). Fixed in c72cd4f — tokens raised to measured
5.0-6.2 (muted-foreground .82, primary/info/success .78) plus the
selected-row code literal (.88 on the wine background). Verdict after
the fix: **36/36, 32 surface×theme pairs, 982 text elements, 0 AA
violations, 0 large-text violations, 0 sub-4.5 review band**.

Real packaged-app screenshots per surface/theme pair (32 PNG) live in
`RimLoc-evidence/reviewer/2026-10-17-ui12-aa/screenshots` with the full
JSON report (sha256 8295aebe…); owner copy:
`~/Desktop/rimloc-ui12-aa-evidence-2026-10-17.zip` (sha256 f1a1ab84…).

Perceptual pass (4 screens vision-reviewed: workspace light/dark,
projects light, settings dark): the three-pane editor composition
follows the Lovable canon (file tree / entry list / inspector with the
source block and the translation field), the project library shows real
card + new-project card + onboarding strip, Settings carries theme /
language / zoom / density — no overlays, clipping or unreadable spots.
Per-control decisions: shell, sidebar, tree, list, inspector and
library = ADOPT (canon layout, live data); density/zoom controls,
classification chips, exchange block = IMPROVE (beyond canon, owner
audit Oct-14); Focus/Overview modes = INTENTIONAL_DIFFERENCE (product
decision, drafts survive); no FIX-class visual findings at the audited
states. Interactive states beyond the audited set (hover popovers,
error banners) stay covered by the DOM lanes, not by this static pass.

Remaining honest residuals (not blocking beta): zoom×density×locale
combinatorial sweep and >10k-row virtualization stress are queued as
P2; the per-control table above covers the audited states only.

## Restored original ID numbering (reviewer, Oct-15)

The Oct-15 verdict restored the ORIGINAL audit numbering; this matrix's IDs
were corrected to match: **UI-06** = scroll & row visibility, **UI-08** =
dark theme/checkbox/tables, **UI-09** = Shell/Projects/Settings/About,
**UI-10** = CLI↔GUI parity, **UI-11** = Source Discovery, **UI-12** = deep
visual audit system (meta). UI-01..05 match the earlier mapping. My Oct-15
morning matrix had UI-08/09/12 misnumbered — corrected here.

## T6 narrow-window lane (980×640, Nov-25)

The narrow-window lane (#161) drives the packaged automation build at the
minimum supported window and measures vertical reachability, which earlier
lanes (horizontal-edge probes only) could not see. Evidence:
`docs/design/evidence/NARROW_WINDOW_EVIDENCE.md` — 100/100 probes after the
fixes, §11A-F 5/5, both themes, 17 surfaces.

| ID | Item | Status | Evidence / remaining |
|----|------|--------|----------------------|
| NW-01 | Sidebar bottom unreachable at min height | **VERIFIED FIXED** | `.app-sidebar` overflowed the 608px content area with `overflow:visible` (content ~822px): Settings/About links painted past the window edge, no scroll affordance. Fix: `overflow-y: auto` (r1-react.css). Lane before: 15 surfaces flagged `shell.about-link`; after: 0 |
| NW-02 | Workspace footer («На главную») unreachable at min height | **VERIFIED FIXED** | unstyled `.ws-page` wrapper + `minmax(530px,…)` editor floor → page ~1105px in a 489px visible box, clipped by `route-content{overflow:hidden}` with no scroll container on the chain. Fix: `ws-page` scrolls (`flex:1; min-height:0; overflow-y:auto`, r1-react.css). Lane before: workspace + dark-workspace flagged; after: 0 |
| NW-03 | Horizontal overflow / sibling overlaps / panel containment at 980×640 | **VERIFIED CLEAN** | zero findings across 17 surfaces, both themes (100/100 probes incl. dark workspace/settings); screenshots in `docs/screenshots/narrow-window/` |

## T7 native-picker lane (pure-AX, Nov-25/26)

Lane: `bash`-free, one command — `.venv-testlab/bin/python -m testlab.ui_automation.lane_native_pickers`
(worktree root; `.venv-testlab` = pyobjc venv). Evidence: `target/logs/pickers-<ts>/`
(report.json, per-round panel trees + PNGs, app stdout/stderr). Latest full run:
`pickers-20261126-091226` — 9 rounds, 9 passed, 0 failed, zero focus events.

| ID | Finding | Verdict | Detail |
|---|---|---|---|
| PK-01 | NSOpenPanel browser rows are not exposed via AX | **PLATFORM LIMITATION (macOS 27.2)** | The panel's NSBrowser columns carry zero AX children (verified on live dumps: `panel4-tree.json` — 203 nodes, browser subtree empty; visually the rows render — screenshot `p20-win1521.png`). Row-based descent is impossible for any AT tooling, not just the lane |
| PK-02 | Panel buttons ignore AXPress in background sessions | **PLATFORM LIMITATION** | Open/Cancel AXPress return err=0 but do nothing while the app is not frontmost; programmatic activation is refused (NSRunningApplication.activate/WithFlags, osascript `activate` — all no-op for a Popen-spawned instance). One live success (probe 6-B) correlates with the app being frontmost |
| PK-03 | The panel's initial location follows NSOSPLastRootDirectory (security-scoped bookmark), not NSNavLastRootDirectory | **VERIFIED** | Deleting the bookmark degraded every panel to a location-less state (empty Where:, Open permanently disabled); NSNav string presets are honoured only while a valid bookmark/health state exists. `defaults` fabrications ( NSURL bookmark blob) are not accepted — the bookmark must come from a real pick. Remedy for CI sessions: one real folder pick in RimLoc restores healthy panels, then rerun the lane |
| PK-04 | Per-control panel arrival + cancel-safety are AX-verifiable | **VERIFIED (lane green)** | path scenario: Where: == the control's own fixture target (`pack-a`/`pack-b`); memory: the remembered root (`po-pack`); «Отмена» closes located panels (`cancel=panel-gone`) and the web readback stays byte-identical; zero focus events across all rounds |
| PK-05 | File-row selection + Open confirm over AX | **DEFERRED → T8 CUA / owner UAT** | Requires an interactive session on this macOS build (PK-01+PK-02); the lane records these rounds honestly as degraded with the remedy note |

## T8 prep probes (Nov-26): background path entry is proven — probes 25–26

Question: can the app's path inputs be filled WITHOUT the native panel and
WITHOUT stealing the owner's focus (the T8 interactive residue shrinks to
the panel confirm itself)?

| ID | Finding | Verdict | Detail |
|---|---|---|---|
| PK-06 | Plain AXSetValue does not change React controlled inputs | **PLATFORM LIMITATION (React)** | `AXUIElementSetAttributeValue(el,'AXValue',…)` returns err=0 but the DOM value stays empty (probe 25): a React controlled input ignores programmatic value writes that do not arrive as input events. Reading AXValue works fine |
| PK-07 | Every picker control has a manually-typeable path input next to the button | **VERIFIED (source)** | `ex.dir`/`ex.poOut` (Existing.tsx), `be.outdir` (BuildExport.tsx), two inputs (Compare.tsx), one (Diagnostics.tsx), `wizard.path-input` («можно ввести вручную», NewProjectWizard.tsx) — all editable `<input>` with `onChange`, none readonly. A human (or any DOM-level driver) can type the path; the picker button is a convenience |
| PK-08 | Embedded WDIO fills React inputs and advances the wizard fully in background | **VERIFIED (probe 26)** | W3C WebDriver against `tauri-plugin-wdio-webdriver` (TCP 4445, `RIMLOC_AUTOMATION=1`): session → click `wizard.open` → `elementSendKeys` into `wizard.path-input` → value round-trips (React onChange fired) → «Далее» advances (step-0 input unmounts) → «Назад» re-mounts the input holding the typed path. Frontmost watchdog: 61 samples, **zero** rimloc-gui frontmost events for the whole session (zero-activation vendor forks hold on the React build) |
| PK-09 | Remaining interactive residue for T8 | **SCOPED DOWN** | Only the NSOpenPanel confirm (row selection + «Открыть») per control — path entry itself is background-capable (PK-07/08); the T8 UAT session is ~10 minutes of panel confirms, everything else stays automated |

Probe scripts: `target/logs/probe-panel25.py`, `probe-panel26.py` (evidence
logs alongside). WDIO channel precedent: `docs/development/testing/WDIO_EMBEDDED_SPIKE.md`
(embedded server, zero-activation forks, 55-min soak PASS).

## T8 session run (Dec-01): the dedicated `rimloc-auto` login session

The lane ran inside the backgrounded login session (UID 503) via the sudo
wrapper, `RIMLOC_LANE_SESSION=1`. Question: how far can full automation go
with the owner session completely untouched?

| ID | Finding | Verdict | Detail |
|---|---|---|---|
| PK-10 | AX reads/actions pass through into the background session, but there is no key window | **PLATFORM LIMITATION** | AX navigation, presses and reads work in-session (panels located at every target); but `AXFocusedApplication` = None — synthetic keystrokes (Escape, Cmd+Shift+G) are unrouted, and window raising gives `AXMain` without `AXFocused` |
| PK-11 | The headless session cannot confirm a native panel at all | **PLATFORM LIMITATION** | Open stays disabled (no browser selection — PK-01), sidebar rows are icon-only in AX and reject AXPress (err −25206), Escape dead (PK-10); probes 27–31 exhausted keyboard/sidebar/menu routes. Panel confirm remains the honest degraded residue |
| PK-12 | WDIO-session bootstrap unlocks the project gate fully | **VERIFIED (lane run 20261201-040216)** | 3 AX confirm attempts → embedded-WDIO fallback types the fixture path and advances the wizard (modal-closed signal = `wizard.overlay` absence; the path input unmounts at step 1 already). 21 rounds, 0 failed, zero focus events, frontmost Finder before/after — owner session untouched |
| PK-13 | Panel arrival + memory + cancel are verified in-session | **VERIFIED** | Where: values correct per scenario (pack-a / out-dir / pack-b / po-pack) across all 21 rounds; cancels clean (`panel-gone`); app healthy throughout — the full arrival/memory coverage the owner-session lane provides holds in the dedicated session |
