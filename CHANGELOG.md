# Changelog

All notable changes to this project will be documented in this file.

## [Unreleased] - 2026-12-06 (Headless CLI Review Fixes)

### Fixed
- **Headless `launch`:** The CLI no longer calls the GUI helper `open_file()`. A failed launch used to open a `QMessageBox` in a process without `QApplication`, which aborted the interpreter. The new `launch_target()` raises instead; the CLI answers with exit code `1` and a JSON error.
- **`--json` with invalid arguments:** Exit code `2` now comes with a JSON error object on stdout; the usage text stays on stderr.
- **`boards close`:** Closing a board left of the selected one no longer moves the selection to a different board.

## [Unreleased] - 2026-11-24 (P-022 Dual-Use Headless CLI, Product Skill & Profile Hardening)

### Added
- **Headless Dual-Use CLI (`softwarecenter_cli.py`, `SoftwareCenter.py`, `launchboards.py`, `pyproject.toml`):** Added a non-GUI CLI supporting `--version`, `--json`, `--profile {softwarecenter,launchboards}`, `--settings-file <ini>`, `boards` (`list|create|rename|close|reactivate|favorite`), `entries` (`list|add|remove`), `search`, `profile` (`export|validate|import --yes`), and `launch [--dry-run]`, sharing `SoftwareCenter`'s exact `QSettings` schema and entry/profile validation logic. Registered console entrypoints (`softwarecenter`, `launchboards`) in `pyproject.toml` while preserving `version = "1.2.0"`.
- **P-022 Product Skill & LLM Entry Points (`SKILL.md`, `llm.txt`, `llms.txt`, `README.md`, `README_de.md`, `README.es.md`):** Added standalone `SKILL.md` (with dual-use guide, CLI workflows, `--yes` safety guardrails, exit codes, and readback checks) and `llm.txt` compatibility pointer, updated `llms.txt` (`Last-checked: 2026-11-24`), and linked them from `pyproject.toml` and documentation.
- **Tests (`tests/test_cli_and_p022.py`):** Added unit, subprocess, GUI/CLI `QSettings` roundtrip, bool-guard regression, and P-022 contract tests.

### Fixed
- **Profile Boolean Type Guards (`SoftwareCenter.py`):** Rejected boolean values for `format_version` in `validate_profile_payload()` (`True == 1` Python edge case) and ignored boolean `current_tab` values in `apply_profile_payload()`.
- **Settings Reload Panel Refresh (`SoftwareCenter.py`):** Called `self._refresh_boards_panel()` at the end of `MainWindow.load_settings()` so favorites loaded on active tabs are reflected immediately when `load_settings()` is invoked directly.

## [Unreleased] - 2026-11-23 (Full Runtime UI Localization & Live `retranslate_ui()` Coverage, I18N-SC-01/02)

### Changed & Fixed
- **Full Runtime UI Localization (`I18N-SC-01`, `SoftwareCenter.py`, `locales/translations.json`):** Wired all remaining hardcoded German UI strings (file-manager titles, launch/missing-file/profile/close/delete/tray dialogs, `SoftwareListItemDelegate` missing-target badge, entry note tooltips, `BoardsPanel` status tooltips & context menu, tab bar accessibility metadata, toolbar/dock titles, and system tray menu actions/search placeholder) through `t(...)`. Expanded `locales/translations.json` from 148 to 166 keys with 100% 6-language parity (`de`, `en`, `es`, `zh`, `ja`, `ru`).
- **Complete Live `retranslate_ui()` (`I18N-SC-02`, `SoftwareCenter.py`):** Extended `MainWindow.retranslate_ui()` along with `BoardsPanel.retranslate_ui()` and `SoftwareListWidget.retranslate_ui()` so switching languages dynamically updates sidebar tabs (`Verlauf`/`Alphabetisch`), `clear_history_btn`, board item tooltips, toolbar/dock titles and tooltips, `act_toggle_boards_panel` icon text and accessible name, `search_edit` metadata/placeholder/tooltip, tab bar accessibility/tooltips, entry tooltips, and the live system tray menu.
- **Tests (`tests/test_i18n.py`):** Added headless tests verifying live language switching across sidebar, toolbar tooltips, dialogs, file-manager titles, and tray menu, and fixed translator singleton state restoration across tests (version `1.2.0` unchanged).

## [Unreleased] - 2026-11-22 (Eleven-Language World Set Documentation & Metadata Parity)

### Documentation and localization
- Add complete Bengali and Portuguese guides, completing the eleven World Set documentation languages with reciprocal navigation and discovery indexing. Runtime UI remains six locales; runtime and version1.2.0 unchanged.
- Add the complete Arabic guide with reciprocal nine-language documentation navigation and discovery indexing. Runtime UI remains six locales; runtime and version1.2.0 unchanged.
- Add the complete Hindi guide with reciprocal eight-language documentation navigation and discovery indexing. Runtime UI remains six locales; runtime and version1.2.0 unchanged.
- Add the complete French guide with reciprocal seven-language documentation navigation and discovery indexing. Runtime UI remains six locales; runtime and version1.2.0 unchanged.
- Add the complete Russian guide, reciprocal six-language navigation and discovery indexing. Documentation languages and the existing six runtime UI languages remain distinct; no runtime or version change.
- Add the complete Japanese README against the corrected source, with reciprocal five-language navigation and discovery indexing. Runtime UI remains six locales; runtime and version1.2.0 are unchanged.
- Correct EN/DE/ES/ZH source descriptions before further translations: describe confirmed profile replacement, user-controlled export fields, platform launch and network limits, QSettings persistence, product separation, actual CI scope, and separate dependency licenses. Replace unsupported competitor guarantees with project capabilities and limits; align discovery text and existing metadata checks. No runtime or version change.
- Added the Simplified Chinese README (`README_zh.md`) and synchronized the EN/DE/ES language selectors and `llms.txt` index. The runtime UI language set remains six locales (`de`, `en`, `es`, `zh`, `ja`, `ru`).

## [Unreleased] - 2026-11-08 (Tier-2 6-Sprachen Windows Store Packaging & Preflight-Linter / TW-SC-15)

### Windows Store Packaging & Policy P-006 Tier-2 Harmonization
- Store Package Metadata: Upgraded `store_package.json` and `store_settings.json` with all 6 target languages (`de-DE`, `en-US`, `es-ES`, `zh-CN`, `ja-JP`, `ru-RU`), policy-compliant short descriptions (`<= 100` characters), and exactly 7 keywords per language (`<= 30` characters, zero third-party trademarks) per Microsoft Partner Center Policy 10.1.3; pinned Store ID `9NHZN7S3FD5F` and identity `Geiger.SoftwareCenter`.
- Multilingual Staging Directory: Created canonical `releases/windowsstore/` staging directory containing `BUILD.md` (build, package, sign and WACK instructions), `WACK_PROTOCOL.md` (metadata & verification matrix), `store_settings.json`, `StoreLogo.png` (50x50), and all 6 localized staging listings (`store_listing_de.md`, `store_listing_en.md`, `store_listing_es.md`, `store_listing_zh.md`, `store_listing_ja.md`, `store_listing_ru.md`).
- Store Listing Harmonization: Expanded `STORE_LISTING.md` with dedicated, comprehensive sections for Español, 简体中文, 日本語, and Русский, complementing existing Deutsch and English listings.
- AppxManifest Multi-Language Resources: Updated `store_package/SoftwareCenter/AppxManifest.xml` `<Resources>` to include all 6 language declarations (`de-DE`, `en-US`, `es-ES`, `zh-CN`, `ja-JP`, `ru-RU`).
- Automated Store Readiness Linter: Implemented `scripts/check_store_readiness.py` with 50+ automated preflight checks across metadata, character limits, manifest resources, store assets, documentation, and translation parity (`STORE READINESS CHECK PASSED, 0 findings`).
- Translation Management CLI Hardening: Hardened `manage_translations.py` with CWD-independent path resolution via `resolve_translation_file()` (148 translation keys with 100% 6-language parity).
- Automated Contract Tests: Expanded `tests/test_store_materials.py` to 7 automated contract tests; overall test suite passes 277 tests, 5 skipped (100% green).
- Version Preservation: Release version `1.2.0` / Store `1.2.0.0` strictly frozen per T-20260920-167562623.

## [Unreleased] - 2026-09-23 (Pfad A: Technical Hygiene, CI Lifecycle & Lock Defense)

### Fixed (Repo Hygiene, T-20260926-510472849)
- Untracked `BEFUNDE.md`, `STORE_CONTRACT.md` (internal Store release/versioning bookkeeping) and `_WARTUNG/msix_staging/` (staged MSIX build output) -- all stay on disk locally (gitignored), nothing was deleted. `PRODUCT_BOUNDARIES.md`, `scripts/verify_product_boundaries.py` and `tests/test_store_contract.py` now cite/check `STORE_LISTING.md`/`WINDOWS_STORE_PREP.md`/`store_package.json` only.
- `MARKETING-LOG.txt` and `RUNTIME_DAILY_CARE.md` were untracked in an earlier, over-eager pass on this branch and are restored here: `MARKETING-LOG.txt` is a deliberate public artifact (`pyproject.toml` project.url, a dedicated test); `RUNTIME_DAILY_CARE.md` is linked from README.md/README_de.md/README.es.md and is genuine migration/ops documentation, not agent scratch state.

### Hygiene & Governance
- Linter Zero-Tolerance: Resolved 7 ruff lint diagnostics (unused imports and import sorting in `SoftwareCenter.py` and `tests/test_ui_accessibility.py`); verified 100% clean across all rule-sets.
- Open-Source Attribution: Created canonical root `NOTICE` attribution file (Lukas Geiger, file-bricks, open-bricks umbrella).
- CI Lifecycle Workflows: Hardened `.github/workflows/stale.yml` (concurrency group, 10-minute timeout) and `.github/workflows/welcome.yml` (concurrency group, 5-minute timeout).
- Multi-Host & Lock Defense: Hardened `.gitignore` with multi-host conflict tokens (`*conflicted copy*`, `* (Kopie)*`, `*-ASUS*`, `*-LAPTOP*`, `*-Mac Studio*`, `*-MacBook*`, `*.rej`, `*.orig`) and fail-closed lock defense (`LOCK*.txt`, `LOCK.user.*`, `LOCK.until.*`, `LOCK.condition.*`, `.automation-lock`, `uv.lock`, `!package-lock.json`).
- PEP 621 Metadata: Added `license-files` and `Notice` project URL to `pyproject.toml`; configured pytest `norecursedirs` and `minversion = "7.0"` while strictly preserving release version `1.2.0` per T-20260920-167562623.
- Documentation & Context Parity: Synchronized tri-lingual documentation (`README.md`, `README_de.md`, `README.es.md`), `THIRD_PARTY_LICENSES.md`, `MARKETING-LOG.txt`, and `llms.txt` with NOTICE attribution and updated test suite count (260+ passed).
- Contract Testing: Expanded `tests/test_metadata.py` with contract tests asserting `NOTICE` file integrity, workflow lifecycle timeouts, and multi-host gitignore defense.

## [1.2.0] - 2026-09-14 (Pfad B: Discoverability, Branding & Governance Parity)

### Added & Enhanced
- Discoverability & Target Personas: Documented 4 distinct target personas (Desktop Power Users, Solo Software Developers & DevOps Engineers, Multi-PC Workstation Operators, Privacy-Conscious Teams) with core responsibilities, pain points, and SoftwareCenter solutions in `README.md`, `README_de.md`, and `README.es.md`.
- Competitive 10-Dimension Matrix: Embedded detailed comparison matrix evaluating SoftwareCenter against Windows Start Menu, Stardock Fences, SyMenu, and Launchy / Flow Launcher across all three README documentation hubs.
- Third-Party License Audit & Governance: Added comprehensive `THIRD_PARTY_LICENSES.md` documenting SPDX license identifiers, dynamic linking compliance for PySide6 (`LGPL-3.0-only`), standalone PyInstaller exception, zero-egress guarantees, and 10 runtime invariants (`INV-LOCAL-01` through `INV-ZEROCOPY-10`).
- Navigation Parity: Unified 24-point Quick Navigation structure across `README.md`, `README_de.md`, and `README.es.md`.
- PEP 621 Metadata: Added `Third-Party Licenses` project URL to `pyproject.toml`.
- LLM Indexing & Context: Synchronized `llms.txt` with latest verification timestamp (2026-09-14) and direct references to `THIRD_PARTY_LICENSES.md`.
- Automated Contracts: Expanded `tests/test_metadata.py` with contract tests asserting target personas, comparative matrix presence, license governance statement, and tri-lingual navigation anchor parity.

## [Unreleased] - 2026-09-13

### Fixed
- README main-window screenshot: `README/screenshots/main.png` predated the reproducible Store screenshot generator and showed an empty, freshly-installed board ("Allgemein", 0 entries) instead of the app's real functionality (T-20260926-413277423). Replaced the README (EN/DE/ES) and `STORE_LISTING.md` reference with the already-existing, regenerated `README/screenshots/store/main-window.png` (populated `Dev` board, produced by `generate_store_screenshots.py`), and removed the stale `main.png`. No LaunchBoards equivalent existed to check -- LaunchBoards has no tracked UI screenshot in this repo.

### Added
- LaunchBoards Banner: Added a dedicated `assets/banner-launchboards.png` (2400x680, blue
  gradient, LaunchBoards shield icon) analogous to the existing SoftwareCenter banner, and
  a new "LaunchBoards" section with the banner in `README.md`, `README_de.md`, and
  `README.es.md`, ahead of the existing sister-product-boundary section
  (T-20260926-802873568).
- Empty-Board Placeholder UI: When a board has 0 items, `SoftwareListWidget.paintEvent` renders a clean, non-intrusive empty-state overlay with title ("Dieses Board ist noch leer") and explanatory hint ("Ziehen Sie beliebige Apps, Dokumente, Ordner oder Verknüpfungen hierher.") adapting dynamically to system theme palettes.
- Help / About Dialog: Added `Hilfe` -> `Über SoftwareCenter` (and `Über LaunchBoards` for sister profile) menu action with version and concise description of the universal organization layer.
- Multi-Language 6-Language Parity: Added translations for the empty-board placeholder, help menu, and about dialog across all 6 Tier-2 languages (`de`, `en`, `es`, `zh`, `ja`, `ru`), maintaining 100% catalog parity (90 keys total).
- New automated test suite `tests/test_empty_board_placeholder.py` validating empty and populated paint events, 6-language translation integrity, and Help/About dialog behavior across languages (232 tests passing total).

### Documentation & Store Communication
- Updated `STORE_LISTING.md` (DE and EN) and `README.md` / `README_de.md` to clearly position SoftwareCenter as a universal organization layer beyond the file system that accommodates apps, documents, project folders, media files, and shortcuts.
- Closed corresponding ROADMAP vision item ("Universeller Ordnungslayer außerhalb des Dateisystems").

## [2026-09-11]

### Internationalization (Tier-2 6-Language Expansion, Policy P-006)
- Expanded multi-language support to the full Policy P-006 Tier-2 standard: German (DE), English (EN), Spanish (ES), Chinese (ZH), Japanese (JA), and Russian (RU).
- Modernized `translator.py` with 4-stage deterministic fallback (`target -> en -> de -> key`), singleton accessor `get_translator()`, shortcut `t()`, and system locale detection.
- Extracted and translated 85 comprehensive GUI strings across all 6 languages in `locales/translations.json` with 100% parity and schema integrity.
- Added language selection menu with exclusive radio group to `MainWindow` in `SoftwareCenter.py`, dynamic `retranslate_ui()` support, and QSettings persistence.
- Enhanced `manage_translations.py` with `--check` validator, directory filtering, and comprehensive PySide6 regex extractors.
- Added Spanish documentation parity with `README.es.md` including Spanish Quick Navigation, dual Mermaid diagrams, and sibling ecosystem cross-links.
- Implemented comprehensive contract test suite `tests/test_i18n.py` (14 new tests) certifying catalog completeness, fallback chains, GUI language switching, and persistence (223 tests passing total).

### Pfad A: Technical Hygiene, CI Hardening & Marketing Certification
- Configured multi-ruleset linting (`E`, `F`, `W`, `I`, `UP`, `B`, `SIM`, `C4`, `RUF`) in `pyproject.toml` and resolved all linter diagnostics.
- Modernized dictionary handling to `dict()`, simplified boolean returns, unified nested conditional logic, and resolved implicit `Optional` type hints across codebase.
- Hardened `.github/workflows/tests.yml` with top-level `concurrency` cancellation and explicit 15-minute job timeouts across all runner jobs (`smoke`, `linux-platform-smoke`, `macos-platform-smoke`).
- Hardened `.gitignore` against multi-host conflict artifacts (`*-WORKSTATION*`, `*-ASUS-GEI*`, `*.sync-conflict-*`, `* (kopie)*`), multi-agent locks (`LOCK.*`, `uv.lock`), and test coverage/wheel directories.
- Expanded PEP 621 metadata with Python 3.13, OS Independent, Windows, Linux, and macOS classifiers. Added `"LLM Ready"`, `"Marketing Log"`, and `"Bug Tracker"` project URLs.
- Created `MARKETING-LOG.txt` establishing target personas, dual-language keyword matrices, competitive comparison matrix, runtime invariants, and hygiene roadmap.
- Expanded contract test suite in `tests/test_metadata.py` certifying CI timeout guardrails, workflow concurrency, gitignore multi-host hardening, and marketing log presence.

## [Unreleased] - 2026-09-10

### Added
- Rich list view item delegate (`SoftwareListItemDelegate`):
  - Solves Task R7 ("LISTENANSICHT WIRKT HORIZONTAL LEER"): renders a structured two-column layout in list view.
  - Left column: 24x24 icon and item label.
  - Right column: secondary metadata displaying `notes` if set, otherwise the target path (middle-elided for clarity).
  - Missing target detection: if a target path is missing or inaccessible, displays a clear warning indicator `[Nicht gefunden: <path>]` in warning color while keeping the item visible and preserved on the board (addressing ROADMAP robustness requirements).
  - Dynamic palette support: text and secondary info adapt cleanly to selection highlight states.
- Dedicated `_exec_context_menu` hook on `SoftwareListWidget` to prevent modal menu execution hangs during headless/offscreen test runs.
- New test suite `tests/test_list_view_delegate.py` covering item delegate rendering, size hinting, notes, paths, missing targets, and icon-mode passthrough.

### Fixed
- QMenu context menu mock delegation in automated test suites: delegated `QMenu.exec` to class mock when patched under PySide6/Shiboken6, preventing modal blocking during headless pytest runs.
- Guarded clipboard copy in `SoftwareListWidget._on_context_menu` against `None` clipboard in headless environments and ensured string type safety.
- Hardened `_edit_entry` with null checks and safe fallback defaults for entry metadata.

## [Unreleased] - 2026-09-09

### Added
- Context menu file manager integration: "Im Explorer anzeigen" (Windows) / "Im Finder anzeigen" (macOS) / "Im Dateimanager anzeigen" (Linux) with active selection and highlighting.
- Context menu "Pfad kopieren": copies entry paths directly to the system clipboard.
- Context menu "Eintrag bearbeiten...": dialog allowing in-place editing of entry labels and optional notes.
- Context menu "Alphabetisch sortieren (A-Z)": alphabetical in-place board sorting with persistent settings synchronization.
- Reactive `entriesChanged` signal chain for automated persistence on sort, edit, and deletion.

## [Unreleased] - 2026-09-08

### Security
- The elevated WACK helper no longer discovers `appcert.exe` through the
  inherited `PATH`; implicit discovery is restricted to Windows SDK locations,
  while non-standard installations remain available through explicit
  `--appcert` selection.

## [1.2.0] - 2026-09-07

### Pfad B: Discoverability, Documentation Parity & Security Hardening
- **Bilingual README Architecture:** Synchronized comprehensive German and English documentation (`README.md` and `README_de.md`) with structured 14-point Quick Navigation anchor links.
- **Dual Mermaid Diagrams:** Integrated interactive system architecture flowchart (`flowchart TD`) and end-to-end desktop shortcut ingestion, resolution, tab assignment, and profile export lifecycle sequence diagram (`sequenceDiagram`).
- **Core Capabilities & Safety Invariants:** Established explicit guarantees table: 100% Local-First / Zero-Egress, Non-Elevation (runs unprivileged), Non-Destructive target preservation, safe LNK/symlink resolution without script execution, atomic QSettings persistence, and isolated sister-product boundaries.
- **Sibling Ecosystem Matrix:** Formally cross-linked 10 flagship partner desktop applications across `file-bricks`, `doc-bricks`, `dev-bricks`, `ellmos-ai`, and umbrella `open-bricks` (ProFiler, ExplorerPro, CloudLockFixer, knowledgedigest, FormularErstellen, USR_PDFunlock, safe-start-for-codex, MethodenAnalyser, connectors, open-bricks).
- **Hardened Bilingual Security Policy:** Expanded `SECURITY.md` with Supported Versions table (`1.2.x`), 48-hour response SLA, GitHub Security Advisories integration, official contact endpoints, and complete German guidelines.
- **PEP 621 Standard URLs & Linter Configuration:** Enriched `pyproject.toml` with complete `[project.urls]` (Homepage, Repository, Documentation, Issues, Changelog, Security, Parent Organization, Umbrella Ecosystem) and standardized `[tool.ruff]` configuration.
- **Machine-Readable LLM Context:** Synchronized `llms.txt` with Last-checked date (2026-09-07), test verification count (182 tests), sequence lifecycle, and disambiguation boundaries.
- **Automated Metadata & Parity Contract Testsuite:** Implemented `tests/test_metadata.py` with 10 contract tests certifying documentation parity, Quick Navigation links, Mermaid syntax, PEP 621 metadata, and security invariants.

## [Unreleased] - 2026-08-25

- Added a reproducible SoftwareCenter/LaunchBoards product-boundary verifier:
  separate QSettings and single-instance namespaces, native parallel-process
  routing, icons, executables, Store identities, and release paths are checked
  without touching real user settings or mixing SoftwareCenter release hashes.
- Locked the optional web-companion CI boundary into regression tests and
  strengthened the desktop export fixture with aggregate secret-key and
  no-local-file-copy checks.
- Added an explicit Node 20.x CI boundary for the removed `web_companion/`;
  reintroductions must provide `npm test` and the three Node syntax checks.
- Added a redacted, UTF-8 profile export fixture and a real desktop
  export/import roundtrip covering multiple tabs, `kind`/`notes`, umlauts and
  an intentionally missing path. No credentials, tokens or passwords are
  exported; the PWA path remains intentionally absent.
- Reconciled Store documentation with the actual local artifacts: the v1.2.0
  EXE hash is recorded as unsigned and non-WACK.
- Tab-Leiste (R4): Verwaiste Schließen-Knöpfe (`QAbstractButton`-Kinder der `QTabBar`) werden in `_update_tab_closable_state()` beim Umschalten zwischen Einzel- und Mehr-Board-Ansichten explizit ausgeblendet, wodurch überlagernde Doppel-X-Artefakte über Tab-Beschriftungen verhindert werden.
- Regressionstests: Testabdeckung für TabBar-Close-Button-Lebenszyklus (`tests/test_tabbar_orphan_close_button.py`) und Unit-Regressionstest (`TestBugR4_TabBarOrphanCloseButtons` in `tests/test_bug_regressions.py`) verifiziert.

## [Unreleased] - 2026-08-13

### Store-Resubmit nach Ablehnung 10.1.1.3

- Store-Screenshots kommen nicht mehr aus dem Qt-Offscreen-Plugin. Dieses rendert
  auf Windows keine Glyphen; die eingereichten PNGs zeigten Kästchen statt Text
  und wurden am 2026-08-11 nach Policy 10.1.1.3 („Inaccurate Representation")
  abgelehnt. `generate_store_screenshots.py` nutzt jetzt das im Haus bereits
  bewährte Rezept aus ProfiPrompt (`a656d01`) und CleanMarkdown (`bf5f226`):
  native Qt-Plattform, Fenster über `Qt.WA_DontShowOnScreen` trotzdem unsichtbar,
  isoliertes Temp-APPDATA und ein Font-Rendering-Selbsttest vor dem Capture.
- `_assert_font_rendering()` prüft zweistufig: Plattform-Plugin und eine echte
  Glyphen-Probe (A/B/g/8/M einzeln rendern — bei Tofu sind alle Renderings
  identisch, weil jede Glyphe dasselbe .notdef-Kästchen ist). Der Lauf bricht mit
  klarem Fehler ab, statt lautlos unlesbare Bilder zu schreiben. Empirisch
  belegt: unter `offscreen` liefert die Probe `False`, auf `windows` `True`.
- Die vier Store-PNGs werden aus einem gespeicherten und neu geladenen Profil
  aufgenommen — so, wie ein wiederkehrender Nutzer die App sieht — und zeigen
  jetzt vier verschiedene Ansichten statt zweimal dasselbe Board.
- Jeder Screenshot wird beim Erzeugen gegen die Store-Mindestgröße 1366x768
  geprüft.
- Bildkomposition nachgebessert: Die vorherigen 1600x960-Aufnahmen zeigten sechs
  bzw. vierzehn Kacheln in einem sonst leeren Fenster — rund 80 % weiße Fläche.
  Ein so leeres Fenster zeigt das Produkt nicht so, wie es benutzt wird, und lädt
  dieselbe Bewertung nach 10.1.1.3 erneut ein. Jetzt: kompakteres Fenster
  1440x900 und eine tabellengesteuerte Demo-Sammlung mit 80 (Arbeitsplatz),
  78 (Office), 24 (Review) und 10 (Setup) frei erfundenen, neutralen Einträgen.
  Die Kachelansichten füllen damit sieben Reihen, die Listenansichten laufen über
  die volle Fensterhöhe.
- Versions-Mismatch aufgelöst: Runtime, `pyproject.toml`, `store_package.json`,
  Staging-Manifest, `STORE_CONTRACT.md` und `STORE_LISTING.md` führen einheitlich
  1.2.0 bzw. 1.2.0.0. Ein neuer Test in `tests/test_store_contract.py` hält die
  Quellen zusammen.

## [Unreleased] - 2026-08-04

### Maintenance & Discoverability
- Added `file-bricks` ecosystem and `open-bricks` umbrella badges to `README.md` and `README_de.md`.
- Enhanced GFM callout note for `llms.txt` and machine-readable index discovery.
- Refreshed verification timestamps to 2026-08-04 across documentation and `llms.txt`.
- Revalidated Pytest test suite (161/161 passed 100% green).

## [Unreleased] - 2026-08-02

### Maintenance

- Revalidated the local source with 161 passing Pytest tests, Linux and macOS
  platform smokes, compileall, JSON validation, and the Windows WACK dry-run.
- Refreshed the README and `llms.txt` verification dates to 2026-08-02.
- Recorded 11 existing Ruff style/import findings for a future focused cleanup;
  no code or release artifact was changed in this maintenance pass.

## [Unreleased] - 2026-07-28

- Ported the launcher-catalog reconciliation routine into the Plan-D repository
  as `scripts/softwarecenter_sync.py`. Catalog, registry, software root, and
  local development root are now explicit CLI inputs instead of being derived
  from the script location.
- The catalog runtime remains dry-run by default, retains both QSettings
  profiles and `SUPPRESSED` semantics, starts no shell, and gates `--apply`
  behind process readback plus a local profile/registry backup.
- Added regression coverage and a pinned-runtime scheduler migration/rollback
  contract in `RUNTIME_DAILY_CARE.md`. No live scheduler or Windows Task is
  changed by this source update.
- The Windows build entrypoint now derives the release artifact directory and
  filename from `project.version` in `pyproject.toml`. Current builds therefore
  land under `releases/v1.2.0/SoftwareCenter-1.2.0-win64.exe` instead of
  overwriting the historical v1.0.0 artifact with newer code.
- Added a stdlib-only version reader and regression coverage for the versioned
  build contract.
- The build-exclude scanner is now resolved from `SOFTWARE_ROOT` or the
  standard `OneDrive/.TOPICS/.SOFTWARE` root instead of the nonexistent
  `C:\_Local_DEV\_tools` fallback.
- Updated the README test badges after the expanded suite passed 126/126.

### Added

- Preserved the authorized desktop icon master files and dormant packaging
  source variants recovered from the controlled OneDrive handoff.

### Fixed

- Path helpers now reject missing and non-string launch targets safely
  (`BUGSWEEP-41`), including list entries without a stored `UserRole` path.
- Revalidated the headless suite after the controlled remote rebase:
  124 tests pass.

## [Unreleased] - 2026-07-27

### Discoverability & README Design
- Added Mermaid System Architecture Diagrams to `README.md` and `README_de.md` illustrating PySide6 UI, platform resolvers, QSettings persistence, JSON profile exchange, and Windows Store packaging pipeline.
- Synchronized Pytest status badge (`118 passed`).
- Updated `llms.txt`, `README.md`, and `README_de.md` timestamps (`Last-checked: 2026-07-27`).
- Verified 118/118 Pytest test suite pass.

## [Unreleased] - 2026-07-26

### Added
- Windows Store Release Readiness (TW-SC-02): Created `WINDOWS_STORE_PREP.md`, `SUPPORT.md`, and automated test suite `tests/test_store_materials.py` (118/118 tests passed) validating canonical store metadata, package identity (`Geiger.SoftwareCenter`), capabilities (`runFullTrust`), category, executable reference, and privacy/support documentation.

## [Unreleased] - 2026-07-25

### Maintenance & Technical Hygiene
- Standardized PEP 621 `pyproject.toml` with `[tool.pytest.ini_options]` (`pythonpath = "."`), enabling direct invocation of `pytest`.
- Updated `llms.txt`, `README.md`, and `README_de.md` timestamps (`Last-checked: 2026-07-25`).
- Added Shields.io badges and GFM LLM Integration Note (`> [!NOTE]`) to `README.md` and `README_de.md`.

### Removed
- Web/PWA-Companion entfernt — Usecase-Prüfung 2026-07-23 (LG): reine Leseansicht ohne Startfunktion, kein Nutzer-Usecase; Profil-Export bleibt erhalten.

### Changed

- Store metadata now has one documented source of truth: `store_package.json`.
  The local packaging settings and staging manifest must mirror its identity,
  executable, `runFullTrust` capability, resources, URLs and category.

### Fixed

- v1.0.0 release documentation no longer implies a verified Windows EXE: the
  retained EXE hash differs from the expected manifest hash and is unsigned, so
  the release stays blocked pending a reproducible authorized rebuild.

### Build / Release
- Icon/EXE/START-Health-Check 2026-06-19: vorhandenes `icon.ico` weiterverwendet, `START.bat` auf EXE-first umgestellt, `build_exe.bat` auf lokalen Buildpfad `C:\_Local_DEV\codex_build\softwarecenter` mit Build-Exclude-Scanner aktualisiert und `SoftwareCenter.exe` neu gebaut.
- EXE neu gebaut 2026-06-01 (PyInstaller, `SoftwareCenter.spec`); 9/9 Tests grün, Smoke-Test bestanden. Vorherige EXE: 2026-05-01.

### Added
- Tray-Zuverlässigkeit (Ticket T-20260721-02): Icons werden jetzt über eine zentrale `resource_path()`-Auflösung geladen (mit `sys._MEIPASS`-Fallback für den PyInstaller-Onefile-Build) und fallen bei fehlender ICO-Datei auf das Fenster-Icon, zuletzt auf ein Qt-Standardicon zurück — nie mehr ein stillschweigendes Null-Icon. `build_exe.bat` und `SoftwareCenter.spec` bündeln `icon.ico` jetzt zusätzlich als Laufzeit-Ressource (`--add-data`/`datas`), nicht mehr nur als EXE-Metadaten-Icon. Der Vertrag „Schalter an/aus" ist jetzt exakt: aus = kein Tray-Icon (Schließen beendet die App), an = Icon sofort erzeugen, Ausschalten entfernt es sofort. Ist der Systemtray beim Start nicht verfügbar, versucht die App bis zu 5× im Abstand von 1,5s erneut und zeigt danach einen sichtbaren Hinweis; die App läuft niemals unsichtbar ohne Tray weiter. Beide Produktprofile (SoftwareCenter, LaunchBoards) nutzen weiterhin eigene Namen, Icons und QSettings-Namespaces.
- Tray-Navigation (Ticket T-20260721-03): Das Tray-Menü listet jetzt alle aktiven Boards (Stufe 1, Auswahl öffnet das Hauptfenster direkt auf dem Board) und bietet pro Board ein Untermenü mit den hinterlegten Einträgen (Stufe 2, Start über denselben sicheren `open_file`-Pfad wie im Hauptfenster); nicht-favorisierte Boards zeigen höchstens 10 Einträge plus „… N weitere"-Hinweis, Favoriten-Boards vollständig. Bei mehr als 20 aktiven Boards schaltet das Menü automatisch auf reine Stufe 1 zurück. Ein Suchfeld oben im Menü filtert live über Board-Namen und Eintrags-Labels (Praefix-/Substring-Ranking); Enter aktiviert den besten Treffer. Das Menü baut sich bei jedem Öffnen aus dem Live-Zustand neu auf, sodass Umbenennen, Schließen, Reaktivieren und endgültiges Löschen nie verwaiste Einträge hinterlassen. Geschlossene Boards erscheinen nicht im Tray. Tests in `tests/test_tray_navigation.py`.
- Board-Lebenszyklus (Ticket T-20260721-01): Jedes Board (Tab) besitzt jetzt eine feste, dauerhafte Identität. „Board schließen" entfernt es nur aus der Tab-Leiste (`closed_at` wird gesetzt); Name, Einträge, Reihenfolge, Ansicht und Favorit-Status bleiben vollständig erhalten und überleben einen Neustart. Neues Seitenfenster (Hamburger-Button „☰" rechts oben in der Toolbar) listet ALLE Boards mit zwei Reitern „Verlauf" (zuletzt geschlossenes Board zuerst) und „Alphabetisch"; die zuletzt gewählte Ansicht wird gemerkt. Rechtsklick im Panel bietet „Favorit" (gelber Stern) und „Löschen" (Mülleimer-Icon) — endgültiges Löschen fragt nur bei Favoriten nach, Nicht-Favoriten werden sofort entfernt. Neue Einstellung „Einfacher Modus" (Datei-Menü, kein Default) zeigt nur den Verlauf ohne Favoriten und ergänzt einen „Verlauf leeren"-Button, der geschlossene Nicht-Favoriten endgültig löscht und Favoriten verschont. Bestehende gespeicherte Boards werden beim ersten Start verlustfrei als aktive Boards migriert. Gilt gemeinsam für SoftwareCenter und LaunchBoards (geteilter Kern, getrennte QSettings-Profile). Tests in `tests/test_board_lifecycle.py`.
- Neues App-Icon im Superman-Wappen-Stil: rotes Schild mit fettem, leicht schrägem weißem „SC" und weißem Rand. Reproduzierbar über `generate_icon.py`; ersetzt `icon.ico`, `DesktopIcon.ico`, die Windows-Store-Logos (`store_assets/*.png`) sowie die PWA-Icons und das `icon.svg` des Web-Companions (maskable-/apple-touch-Varianten mit rotem Vollhintergrund).
- Kontextmenü „Senden an" (verschieben) und „Duplizieren auf" (kopieren): Einträge lassen sich per Rechtsklick auf ein anderes Board (Tab) verschieben oder zusätzlich dort anzeigen. Submenüs listen alle Boards außer dem aktuellen und erscheinen nur bei vorhandener Auswahl und mindestens einem weiteren Board. Label, Typ und Notizen bleiben erhalten, bereits vorhandene Pfade werden im Ziel-Board nicht dupliziert. Tests in `tests/test_features_board_transfer.py`.

### Changed
- UX-/Accessibility-Review: Die kompakte `x`-Schaltfläche zum Schließen von Boards bleibt visuell unverändert, exponiert im Tab-Bar-Kontext jetzt aber sprechende Tooltips sowie tabbezogene Accessible Names und Descriptions statt praktisch nur eines Symbols.
- Windows-`.lnk`-Dateien, die auf eine `.exe` oder einen Ordner zeigen, werden beim Hinzufügen jetzt als Originalziel gespeichert und angezeigt; direkte Ordner-Drops werden ebenfalls unterstützt, nicht auflösbare Links bleiben kompatibel als `.lnk`-Eintrag erhalten.
- Web Companion: Service-Worker-Cache auf v3 angehoben und Offline-Fetch-Fehler liefern jetzt einen HTTP-503-Fallback statt unkontrolliert zu scheitern.
- Die Windows-Store-Vorbereitung enthält jetzt ein reproduzierbares Screenshot-Set aus der echten Desktop-Oberfläche statt nur eines offenen TODO-Markers.
- README.md, README_de.md, `llms.txt`, and store listing copy now include sharper discovery positioning for SoftwareCenter as a local-first PySide6 app launcher and desktop shortcut organizer, with explicit disambiguation from Microsoft/SCCM Software Center, app stores, package managers, and remote deployment portals.
- UX-/Accessibility-Review: Der einzige verbleibende Tab zeigt kein irreführendes Schließen-Symbol mehr; die Schaltfläche erscheint erst wieder, wenn wirklich mehr als ein Tab vorhanden ist.
- The Windows Store path now has a reproducible local WACK runner plus a documented manual test protocol instead of an undocumented final certification step.
- macOS source smoke is now documented and wired into CI for `.app` import, `open` launching, settings persistence, and profile export verification.
- Linux-`.desktop`-Launcher verwerfen jetzt auch eingebettete Feldcode-Argumente wie `--open=%f` oder `--profile=%u`, statt sie als wörtliche Platzhalter an Prozesse weiterzureichen.
- Der neue `web_companion/`-Reader stellt exportierte Profile jetzt als statische PWA für Android, iOS und Desktop dar, inklusive Offline-Wiederherstellung und Install-Hinweisen.
- README, contributing guide, privacy policy, and release notes refreshed for the `file-bricks/SoftwareCenter` GitHub repository.
- Documented local smoke checks and clarified that build artifacts stay out of version control.
- Linux source smoke documented and wired into CI for `.desktop` import, launch fallback, settings persistence, and export verification.
- Store listing metadata refreshed for current screenshots, capability metadata, and local QSettings wording.
- View toggles now stay in sync when switching tabs, and the last active tab is restored on startup.
- macOS `.app` bundles are now accepted as launch targets via drag and drop, matching the documented cross-platform scope.
- Linux `.desktop` launchers now show their declared app name and start via their `Exec` command instead of being treated like generic files.
- `QSettings` persist tabs now store structured entry metadata as `entries_json`, while legacy `paths` imports remain readable.
- GitHub Actions now install the app dependencies and run the PySide6 regression tests on Python 3.10, 3.11, and 3.12.

### Added
- Regressionstests für Windows-Shortcut-Auflösung, Ordner-Drops und den Fallback auf unveränderte `.lnk`-Einträge.
- `generate_store_screenshots.py` für reproduzierbare Windows-Store-Screenshots und `README/screenshots/store/README.md` als Generator-Doku.
- Regressionstest `tests/test_store_screenshots.py` für PNG-Header, Mindestauflösung und `summary.json`.
- `llms.txt` in the repository root for LLM documentation visibility.
- Regressionstest dafür, dass die Tab-Schließen-Schaltfläche beim letzten verbleibenden Tab ausgeblendet bleibt und nach dem Hinzufügen weiterer Tabs wieder erscheint.
- `scripts/run_windows_wack.py` for local Windows App Certification Kit dry-runs, real runs, and XML-to-JSON report summaries.
- Regression tests for the WACK helper, covering MSIX/report path resolution and report parsing.
- `tests/macos_platform_smoke.py` as a reproducible headless macOS source smoke for `.app` bundles and profile persistence.
- Regressionstest für Linux-`.desktop`-Launcher mit eingebetteten Feldcodes, damit nur echte statische Argumente übrig bleiben und Escapes wie `%%f` korrekt erhalten werden.
- `web_companion/` mit lokaler Profilansicht, Demo-Profil, Manifest, Service Worker und Node-Smokes für `softwarecenter-profile-v1.json`.
- GitHub Actions smoke-test workflow for Python syntax and JSON metadata validation.
- `tests/linux_platform_smoke.py` as a reproducible headless Linux source smoke for `.desktop` launchers and profile persistence.
- Regression tests for tab/view state restoration and macOS `.app` bundle support.
- Regression tests for Linux `.desktop` launchers (display name and command execution).
- Public exchange-format documentation for `softwarecenter-profile-v1.json`; local planning notes stay outside the repository.
- Profile export/import via `Datei -> Profil exportieren/importieren` and matching toolbar actions.
- `EXPORTFORMAT.md` with the `softwarecenter-profile-v1.json` schema, `kind` values, and import behavior.
- Regression tests for portable profile export/import and metadata persistence.
- Community workflows updated to current `actions/stale` and `actions/first-interaction` majors.

## [1.0.0] - 2026-02-28

### Added
- Tab-basierte Organisation von Software-Verknüpfungen
- Drag & Drop zum Hinzufügen von Dateien
- Kachel- und Listenansicht
- Kontextmenü (Öffnen/Starten, Löschen)
- Persistente Speicherung von Tabs, Inhalten und Fensterposition
- Tab-Verwaltung (erstellen, umbenennen, schließen, verschieben)
- Cross-Platform-Unterstützung (Windows, macOS, Linux)
- Native System-Icons für Anwendungen
- Anwendungs-Icon
