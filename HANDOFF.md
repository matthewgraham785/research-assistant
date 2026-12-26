# Noetic Margins: development handoff

**Start here:** Read [AGENTS.md](AGENTS.md) for the teaching workflow, who
edits and commits, and the README attribution and private journal conventions.
These instructions apply even if your assistant does not load AGENTS.md automatically.

**Baseline:** Version 1.8 desktop preview, G5.6A checkpoint after `0e8624c`.
**Next: finish scroll focus indicators**, then G5.6B forms and dialogs.
This is a public snapshot, not a release certification. Check `git status` and
`git log --oneline -8` for changes since this baseline.

The earlier review at `64d77f0` predates G1. Its backup findings still apply.

## Project purpose and objectives

Build a local research notebook for academic papers and a practical way to
learn Python. Help readers distinguish what a paper says from their own
questions, observations, and ideas. Keep reading and writing usable offline.
Export to Markdown for optional discussion **after** personal analysis. There
is no automatic upload, AI API, account system, hosting, or shared database.

## Current development phase

The Version 1.7 CLI remains usable alongside the PySide6 preview. The core
workflows for A through F are implemented. The broader design still includes
unfinished work, notably keyboard customization, persistent paper IDs, and crash recovery.
Version 1.8 is not a packaged release. See the [milestones](README.md#version-18-milestones)
and [approved design decisions](DESIGN.md#milestone-g-roadmap).

## Technology stack and dependencies

Windows desktop, Python 3.14 development environment, PowerShell, and VS Code.
[requirements-gui.txt](requirements-gui.txt) pins PySide6 6.12.1 (Qt Widgets,
Qt PDF, Qt PDF Widgets) and pypdf 7.4.0 (text extraction). The CLI needs
pypdf but not Qt. Storage uses local JSON, files, and Qt settings. Windows
file launching uses `os.startfile()`; cross-platform support is not established.

## Repository structure

| Path | Role |
| --- | --- |
| [main.py](main.py) | GUI entry point. `MainWindow` builds the sidebar, stacked workspaces, dialogs, and paper tabs. `PdfViewer` and `ProtectedDialog` handle viewer events and draft warnings. |
| [themes.py](themes.py) | Theme resolution, shared Qt stylesheets, sidebar styling and wordmark. |
| [assets](assets) | Bundled Orbitron and Source Serif 4 fonts, Lucide icons, D1 SVG, year arrows, and license texts. Copy the entire tree for GUI tests. |
| [paper_library.py](paper_library.py) | CLI entry point and shared data, validation, search, PDF, dashboard, export, and backup helpers. The terminal loop is guarded by `__main__`. |
| [sample_papers.json](sample_papers.json) | Public example records. Not loaded automatically. |
| [README.md](README.md), [DESIGN.md](DESIGN.md) | Current usage versus planned behavior and release checks. |
| [AGENTS.md](AGENTS.md), [.gitignore](.gitignore) | Collaboration and privacy conventions. |
| `papers.json`, `papers.json.tmp`, `pdfs/`, `backups/`, `exports/` | Local data beside the source, not public fixtures. Only the PDF directory placeholder is tracked. |

## Implemented features

The following describes the working surfaces. See verification below for
which paths were exercised and which still need testing.

- **Papers:** add, edit, duplicate warnings, DOI and source URL, tags, status,
  date added, PDF attachment, and confirmed deletion without deleting the PDF.
- **Research:** status-based opening tabs, Discovery, freeform Notes with
  three-second idle autosave and manual save, dated Reading Journal, Final
  Review, and draft warnings. Other editors do not all autosave.
- **Reading:** embedded PDF and full six-tab notebook, draggable splitter, navigation, zoom,
  bookmarks, external viewer, and separate extraction and search in PDF Text.
- **Library:** live matching across metadata, responses, notes, journal, and
  saved PDF text; match context, counts, combined filters, and sortable columns.
- **Dashboard:** clickable status counts, reading progress, next steps, recent
  papers, and the five newest dated journal entries. Open details, read an
  attached PDF, add an entry, or go directly to a paper's Reading Journal.
- **Tools:** local Markdown export with selectable papers and Save As; automatic
  and manual library backups, validated preview, and confirmed full replacement.

## Features under development

G1 covers the dashboard, library, forms, research tabs, PDF controls and search,
export, backups, and message boxes. G2 adds a branded, collapsible sidebar
with Workspace and Tools sections. G3 includes the adaptive dashboard, journal
activity, and a resizable, read-only My Library preview. G4 now shows the full
notebook alongside the PDF. Show PDF and Hide PDF are ordinary pane controls;
Focus or F11 enters full-screen Reading, Writing, or Research mode.
G5.1 adapts Paper Details to smaller displays. G5.2 adds Settings in both
sidebar layouts and via Ctrl+comma. G5.3 adds independent interface and notebook
scaling. G5.4 adds one About dialog shared by the sidebar and Settings.
G5.5 adds main-window shortcuts and an F1 reference. The main list comes from
`setup_shortcuts()`; contextual help in `open_shortcuts()` is maintained manually.

## Known bugs and limitations

- The 800 × 800 focus regression passed after G5.1. Toolbar orientation is
  chosen at creation, not recomputed on monitor changes. Mixed-DPI behavior,
  Windows scaling, and other dialogs are not covered by those tests.
- PDF Text searches extracted text only. Native rendered-page search has not
  been implemented or approved as the next task.

- Failed backup creation or replacement during a save can leave
  `papers.json.tmp`. The original survived simulated failures; a later
  successful save cleared the temporary file. Do not delete user files as cleanup.
- A previous offscreen sizing check found Backup & Restore required 982 px
  when asked to fit 900 px. Recheck with current controls and Windows scaling.
- Autosaves can create frequent full-library backups. No automatic retention
  policy is active. Backups include PDF paths and extracted text, not PDF files.
- Restore rejects an entire backup if any paper has a missing or unfamiliar
  status, or a year that is not an integer. The GUI can display and edit papers
  with such statuses, and `save_papers()` does not validate, so a library can
  produce backups it cannot restore. New papers added in the GUI always get a
  valid status. Decide how to handle older records during G6.
- A bookmark follows a normalized PDF path, not a paper ID or paragraph.
  Moving a file loses the association; sharing a path shares the bookmark.
- No OCR for image-only PDFs. Saves compare current data in several workflows,
  but there is no multi-process locking guarantee.

## Verified functionality and tests performed

**G5.6A checkpoint:** The Windows audit before the styling edits verified
focus return and subsequent Tab navigation for Shortcuts, F1, About and
Settings at Light 100% expanded and Dark 200% compact. Nested About preserved
the Settings selection. The owner confirmed improved Paper Details rendering.

Saved-code offscreen checks found names on all 20 library Tab stops in the
test setup. Focused and unfocused images matched for About at both settings
and for the preview at Light 100%, but not Dark 200%. Screen reader speech
and contrast compliance were not tested.

**G5.5 checkpoint:** The owner reported the shortcuts worked and approved the
Lucide icons. Offscreen tests on saved code with isolated data checked both
icons and the read-only six-binding list via F1 and the sidebar at Light 100%
(expanded) and Dark 200% (compact). Tab reached Close. Ctrl+K selected search
text; protected shortcuts were disabled in search. From the table, Ctrl+B
toggled the sidebar and Ctrl+N, Ctrl+E and Ctrl+, opened the expected dialogs.
Arrow keys, Tab out and Shift+Tab back, both Enter keys, single and double
click, and Escape were exercised with two temporary papers. The intended
paper opened. See G5.6A for subsequent native focus checks.

**G5.4 checkpoint:** Offscreen Qt tests on the saved code used disposable
papers and isolated settings. All 36 checks passed across Light and Dark at
100% (expanded sidebar) and 200% (compact). Both launch paths opened About
with a loaded logo and focused scroll area. Page Down reached the end without
horizontal overflow. Escape from the sidebar path and Close from Settings
dismissed About. Unsaved theme selection survived; canceling left the stored
theme unchanged. Test papers, backup, and PDF were unchanged.

The rerun included 16 checks across eight dialog openings for section order,
OpenAI Codex attribution, and the statement that the app has no built-in AI
service. These checks verify the displayed disclosure, not network behavior.

The parent retained the launching button as its focus widget, but the offscreen
platform reported no active window after dismissal. See G5.6A for native results.

**G5.3 checkpoint:** Offscreen Qt tests with temporary data and isolated settings
exercised both themes at requested widths of 800, 1200, and 1920 px, height 760,
at 100%, 125%, 150%, 175%, 200%, then back to 100%. Dashboard horizontal
overflow was zero. Visible adaptive controls fit without overlap. Preview
hide/show passed. At 1200 × 760 and 200%, the table viewport increased from
9 to 166 px with the test paper. Requested widths are not guaranteed: at
200% the minimum window width reached 818 px in a separate run.

Separate checks passed for independent notebook and interface sizes, PDF
Fit to Width, focus editor overrides and restoration, Save, Cancel, defaults,
restart, and preservation of unrelated preferences and disposable data.
These were not native Windows DPI or multi-monitor tests.

**G5.2 checkpoint:** The owner approved the Settings layout. Offscreen checks
used disposable papers, a PDF, a backup, and isolated INI settings across fresh
processes. Verified sidebar and shortcut access, Tab order through six fields,
Save, Cancel, declining a reset, cancelling a confirmed reset, saving defaults,
and restart persistence. Checked sidebar theme synchronization, library search,
tag filter and selection, and Writing/Research editor sizes in focus. Sampled
the form background in light and dark after the scoped style fix. Test library,
PDF, backup, and unrelated preference values were unchanged. Native Windows
settings write failures and screen-reader behavior were not tested.

**G5.1 checkpoint:** Offscreen PySide6 checks on the saved code used temporary
source copies, isolated settings, and a generated multipage PDF at 800 × 800,
1024 × 768, 1280 × 720, and 1920 × 1080. The earlier zoom test reproduced
a jump from page two to page one at the two larger sizes. After the fix,
zoom in, out, and in again kept page two at all four sizes. F11 entry,
Research, Writing, Reading, return to Research, and Escape exit passed.
Checked focus toolbar direction, key control bounds, notebook and viewer
visibility, and restoration of window dimensions, PDF page, and zoom.
These were ad hoc simulations, not a native multi-monitor accessibility audit.

**G4 focus checkpoint:** The owner reported the layout looked fine. Offscreen
tests with disposable records and isolated settings reproduced a page jump at
1280 × 720 before the fix. Afterward, at 1280 × 720 and 1920 × 1080, tests
kept page two and custom zoom through all three modes and exit. F11, Escape,
return to the original tab, independent divider settings, editor size choices,
an unfinished Discovery draft, Notes autosave, and unreadable-PDF fallback
passed. A simulated Notes write failure showed the failure status, retained
the draft, and allowed a successful manual retry. Dashboard, activity, notebook,
and library regression checks passed. These were not native Windows display,
high-DPI, or exhaustive nested-dialog keyboard tests.

**G4 notebook checkpoint:** The owner approved the toolbar and available
notebook space. Offscreen tests with disposable data and isolated settings
opened a multipage PDF from the dashboard, switched through all six tabs,
and hid and showed the PDF without losing the page, custom zoom, divider,
or Discovery draft. Reopening restored the page and divider. Notes autosaved
on another tab, and cancelling the draft warning kept Paper Details open.
An unreadable PDF and a simulated attachment change to an unreadable file
left the notebook available. The attachment test stubbed the edit form.

Library preview, double-click, and Read PDF routing passed in Light and Dark.
Dashboard journal routing after sorting and saving a new entry also passed.
These earlier notebook checks predated focus. Not every attachment change or
zoom persistence across restarts was tested.

**G3 dashboard checkpoint:** The owner tested and approved the adaptive
dashboard and activity feed. Offscreen checks with disposable data and
isolated preferences covered both themes, wide and stacked layouts, sidebar
reflow, empty states, long titles, count shortcuts with existing filters,
and PDF button availability. Paper and PDF action routing used mocked targets.
All five View Journal buttons opened the expected paper and tab after reverse
sorting, including completed papers. Checks covered newest-first ordering,
the five-entry limit, missing and invalid timestamps, preview truncation,
next-step fallback, and refresh after saving a temporary journal entry.

**G3 library checkpoint:** The owner tested and approved the preview. Offscreen
checks with disposable data and isolated preferences covered empty records,
duplicate titles, mouse and keyboard selection, sorting, filtering, long notes
with literal HTML characters, missing attachments, resizing, divider movement,
and visibility after reopening. Open Paper, double-click, and Read PDF reached
the expected paper and tab in Light and Dark. Editing retained the selected
paper. After the final fix, deletion and equal-size and smaller backup restores
left no current row or selection and disabled both preview actions.

**G2 checkpoint:** The owner tested and approved the typography, icons, layout,
and integrated D1 logo. Offscreen checks with disposable records and isolated
preferences passed for Light, Dark, and System Default selection. They covered
navigation, opening Add Paper, Export and Backup, the compact palette menu,
Ctrl+B, saved preferences across window recreation, and search/sort retention.
These sidebar tests opened and dismissed dialogs, not full save/restore flows.

The resize regression check crossed 949/950 px with both manual preferences.
It verified the toggle and tooltip even when the rail was already compact.
Rendering checks confirmed the full wordmark, centered 40 px D1, both logo
colors, and the fallback N with the SVG omitted from a temporary copy.
These checks do not establish mixed-DPI or screen-reader behavior.

**G1 checks at `a734f39`:** Offscreen tests using disposable data and isolated
settings passed in light and dark for Add/Edit, review editors, journal,
Notes saving and draft protection, PDF navigation, zoom, original page colors,
search highlights, message boxes, export, and protected backup restoration.
All three appearance choices persisted across window recreation. Library
keyboard order, combined filters, sorting, view switching, and Clear All passed.

**Manual Windows check:** The owner confirmed that System Default followed
live Windows light/dark changes. Offscreen Qt reported an unknown system
scheme, so this result comes from the owner's test, not automation.

**Earlier checks at `6fb4e4d`:** temporary source copies, synthetic JSON, isolated
Qt settings, offscreen PySide6, and simulated failures. These were ad hoc
checks, not a committed test suite.

- CLI started, displayed its menu, and exited using option 17.
- Dashboard opened by default. Checked counts, latest journal details, five
  recent entries, long-text wrapping and scrolling, empty and older records,
  workspace switching, and updates after adding, editing, and deleting.
- Checked search labels and counts, combined filters, both sort directions,
  duplicate titles, and correct Notes/edit/delete targets on filtered rows.
- Tested restore cancellation, default No, empty-backup warning, missing,
  malformed and invalid backups, external changes, simulated copy and replace
  failures, and successful restore. Compared protective backup bytes with
  the original and checked refreshed views. Empty restore was canceled.

**Earlier development checks, not rerun for this handoff:** synthetic PDFs
rendered and navigated; split Notes, autosave, delayed discard, and bookmark
and divider persistence were exercised. Desktop and CLI Markdown were compared,
including PDF exclusions. Save As, overwrite refusal, failed writes, and folder
persistence were checked with Qt dialogs and temporary files. Backup preview
and dashboard action buttons were also exercised.

**Checked during the December 23 review:** Python 3.13 on Linux, disposable
copies, and a stand-in for pypdf. PySide6 was not available, so no GUI behavior
was tested in this review.

- `main.py` and `paper_library.py` compiled. The CLI displayed its menu and
  exited using option 17.
- A simulated backup failure left the original library intact and left
  `papers.json.tmp`. The next successful save cleared it.
- `validate_backup()` accepted the sample library. It rejected copies with a
  missing status, an unfamiliar status, or a year stored as text.

## Unverified functionality and assumptions

No tracked automated test suite or CI results establish full coverage. Offscreen
checks do not certify native Windows dialogs, Explorer, visual contrast, screen
readers, high contrast, Windows display scaling at 200%, or real long-running sessions. Do not
assume compatibility with every legacy record, malformed PDF, or simultaneous
writer. Crash recovery and packaged installation are not
verified features. Use [release checks](DESIGN.md#checks-before-release).

## Architectural decisions and rationale

- Keep one library and share CLI helpers. `PROJECT_DIR` comes from the module
  path, not the shell's working directory. A missing library loads as an empty
  list. CLI startup may migrate old tags and write data.
- `refresh_library()` loads data; `display_library()` builds `paper_order`;
  `search_library()` hides rows. Map display rows back to original indexes
  before editing. Never use titles as unique keys or enable independent table
  sorting. Dashboard actions rely on references to the same paper objects.
- `QStackedWidget` preserves library state. The PDF and full notebook share
  one splitter, with one Notes editor and timer. `QSettings` holds local
  preferences, not research records.
- `save_papers()` stages JSON, backs up the existing library, then calls
  `os.replace()`. Validate before restore, confirm replacement, check for
  outside changes, and update the GUI only after success.
- `save_chatgpt_export()` shares formatting and temporary-file handling.
  Markdown includes personal writing. Users decide what to share. Custom
  destinations outside ignored folders may be visible to Git.

## Recent changes

| Commit | Change |
| --- | --- |
| G5.6A checkpoint | Six library accessibility names and Paper Details outline fix. Scroll focus remains open. |
| `0e8624c` | Keyboard table navigation, shortcut registry, F1 reference, and Lucide Keyboard and Info icons. |
| `e62a09f` | Shared About dialog, privacy and export details, Codex disclosure, and acknowledgments. |
| `8f9fccb` | Independent scaling, adaptive control grids, and scrollable library preview. |
| `bef50d3` | Centralized Settings, gear icon, Ctrl+comma, and synchronized library appearance. |
| `6454882` | Adaptive PDF and focus toolbars, screen-aware initial dialog size, and manual zoom page correction. |
| `a24b041` | Three focus modes, workspace restoration, and PDF page preservation. |
| `519331e` | One viewer beside all six notebook tabs, independent PDF visibility. |
| `c1c1d99` | Interactive library preview and selection protection on reload and restore. |
| `f304ae6` | Adaptive layout, count shortcuts, and Recent Research Activity. |
| `022085a` | Documented G2 results and G3 plan. |
| `ddb1e91` | Bundled local assets, integrated D1, and added responsive sidebar navigation. |
| `f7f48a0` | Documented G1 results and G2 plan. |
| `a734f39` | Completed G1 shared themes, appearance selector, and year control icons. |
| `6fb4e4d` | Approved G1-G7 design roadmap; documentation only. |
| `f3cd206` | Desktop backup creation, preview, validation, and protected restore. |
| `f3b4f9c` | Desktop Markdown export, selection, and remembered destination. |
| `be9ceef` | Dashboard and direct research actions. |
| `2d0dd57`, `609dbe0` | Combined filters, readable controls, search context, and sorting. |

## Planned features

Remaining on the roadmap: G5 keyboard customization and accessibility;
G6 data protection and cleanup; G7
end-to-end release testing. Contact and voluntary feedback links are planned
before public release. Version 2.0 targets Windows packaging. See DESIGN.md
for scope and deferrals; not every enhancement is a 1.8 release requirement.

## Recommended next development task

In `themes.py`, finish `get_scroll_focus_stylesheet()` for both named scroll
areas. The saved rule adds a 1 px border only to focused preview. The earlier
two-selector experiment was not the saved implementation.

### Preserve G5.3 behavior

Keep `appearance/interface_scale` and `appearance/notebook_scale` independent
(100–200% in 25-point steps). Focus editor sizes override notebook scaling
temporarily. Keep PDF zoom separate. Preserve adaptive grids and the scrollable
preview. Check small windows at large presets without assuming Qt honored a
requested width below the minimum.

### Preserve G5.2 behavior

- Extend the existing dialog. It reads `appearance/theme`, `sidebar/collapsed`,
  `library/preview_visible`, `focus/preferred_mode`, `focus/writing_text_size`,
  and `focus/research_text_size`. Use the same namespace as the quick controls.
- Keep changes in the form until Save, including confirmed defaults. Never call
  `QSettings.clear()` to reset preferences. Preserve unrelated keys and data.
- Keep the scoped `settingsContent` background and library stylesheet. The
  settings save path checks `QSettings.Status`; use a subclass for test isolation.

### Preserve G5.1 behavior

`create_adaptive_toolbar()` uses available screen width below 1100 logical
pixels to stack control groups. Paper Details caps its initial request at
1200 × 750. The nested `change_zoom()` in `create_pdf_reader_tab()` schedules
a page check via `QTimer.singleShot` after zoom. This fixes a separate jump
from the one handled by `FocusDialog.preserve_pdf_page()`. Keep both paths.

### Preserve G4 focus behavior

`FocusDialog` inherits `ProtectedDialog`. Keep focus logic there rather than
adding a second implementation inside `open_paper_details()`. Preserve the
deferred page check in `preserve_pdf_page()` on entry, mode changes, and exit.
Keep `focus/preferred_mode`, `focus/writing_text_size`,
`focus/research_text_size`, and `focus/research_splitter` separate from
`reading/splitter`. Writing fallback must not overwrite a preferred PDF mode.

The splitter owns the viewer pane at index 0 and the notebook at index 1.
Do not recreate the viewer or editors when changing modes. Attachment edits
can replace the viewer, so recheck availability afterward. Read PDF selects
Notes and shows the PDF; ordinary opens and View Journal start with it hidden.
The old PDF Reader tab and Notes reparenting logic are gone.

### Preserve G3 library behavior

- `LibrarySplitter` switches orientation at 850 px of splitter width.
  `library/preview_visible` stores visibility, not the divider position.
- `get_selected_library_paper()` rejects hidden or missing selections and maps
  through `paper_order`. Sorting preserves the same object, not a title or row.
- Keep `selectionModel().clear()` before replacing `self.papers` during reload
  and restore. `clearSelection()` alone left Qt's current row pointing at a
  different paper after deletion or a smaller restore. It remains appropriate
  inside `display_library()` when rebuilding the view of the same objects.

### Preserve G3 dashboard behavior

- `DashboardScrollArea` changes the existing layout direction at 850 px of
  viewport width, independently of the sidebar's window-width threshold.
- `open_dashboard_filter()` clears previous filters so counts match results.
  Ordinary sidebar navigation preserves the user's search and sort.
- `get_recent_activity()` uses journal timestamps, not paper dates. Notes lack
  modification times. `open_journal=True` targets the journal tab, not a
  specific entry. Keep status-based defaults for ordinary opens.

### Preserve G2 behavior

Keep `sidebar/collapsed` separate from `appearance/theme`. Only a manual toggle
changes the saved layout. Below 950 px, `MainWindow.resizeEvent()` forces the
64 px rail. Above that boundary the sidebar may still be compact by choice.
Measure available content space instead of assuming a 250 px sidebar. Keep
the existing resize handler if adding new layout logic.

### Approved G1 decisions

- Separate decorative borders from stronger interactive borders and focus rings.
- Use blue with white text for light primary actions, cyan with navy text for dark.
- Scope styles by workspace or dialog. Application-level styles target
  `QMessageBox` so unrelated controls keep their own styles.
- Add a reusable System Default / Light / Dark sidebar selector with QSettings
  persistence. Reuse it in G5 Settings; no temporary development switch.

## Acceptance criteria for the next task

- Reserve equal border space with and without focus. Check preview and About
  at 100% and 200% in both themes, with no text shift or clipping.
- Check Tab, Shift+Tab, scrolling, Escape and visible focus on Paper Details
  tabs and buttons. Keep native and offscreen evidence separate.

## Components to leave alone unless required

G5 Settings should not require edits to `paper_library.py`, data migrations, validation,
backup or export formats, PDF paths, bookmark keys, or sort/index mapping.
Do not replace the user's environment settings or edit private records.
Keep changes focused; check before introducing dependencies or broad refactors.

## Running and testing

From the repository root in Windows PowerShell, create the environment only
if missing. Use the explicit interpreter to avoid PATH and activation issues.

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-gui.txt
.\.venv\Scripts\python.exe -m pip check
```

For normal use, run one interface at a time: `.\.venv\Scripts\python.exe main.py`
or `.\.venv\Scripts\python.exe paper_library.py`. **These use the real local
library.** For development tests, use a disposable copy instead:

```powershell
$python = (Resolve-Path .\.venv\Scripts\python.exe).Path
$scratch = Join-Path $env:TEMP ("noetic-test-" + [guid]::NewGuid())
New-Item -ItemType Directory -Path $scratch | Out-Null
Copy-Item main.py,paper_library.py,themes.py -Destination $scratch
Copy-Item assets -Destination $scratch -Recurse
Copy-Item sample_papers.json -Destination (Join-Path $scratch 'papers.json')
& $python (Join-Path $scratch 'paper_library.py')
```

Exit the CLI with 17. For a GUI smoke test with isolated preferences, use the
same PowerShell session.

```powershell
Push-Location $scratch
try {
    @'
from pathlib import Path
import main, paper_library
from PySide6.QtCore import QSettings
from PySide6.QtWidgets import QApplication
assert Path(paper_library.PROJECT_DIR).resolve() == Path.cwd().resolve()
class LocalSettings(QSettings):
    def __init__(self, *args):
        super().__init__(str(Path.cwd() / 'test.ini'), QSettings.IniFormat)

main.QSettings = LocalSettings
app = QApplication([])
window = main.MainWindow()
window.show()
app.exec()
'@ | & $python -
} finally {
    Pop-Location
}
```

This redirects the current GUI's settings constructor, not every future Qt
module. Use only synthetic data and keep file-picker destinations inside the
scratch folder. For empty-library tests, repeat without copying the sample.
Add two same-title papers with different authors, filter and sort, edit one,
and verify the other is untouched. Test restore only in the disposable copy.
For unattended widget tests set `QT_QPA_PLATFORM=offscreen` in the test process
before importing Qt and drive the event loop explicitly.
