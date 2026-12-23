# Noetic Margins: development handoff

**Start here:** Read [AGENTS.md](AGENTS.md) for the teaching workflow, who
edits and commits, and the README attribution and private journal conventions.
These instructions apply even if your assistant does not load AGENTS.md automatically.

**Baseline:** application and design reviewed at `6fb4e4d`. Version 1.8 desktop
preview, Milestone G planned. **Resume at G1: My Library toolbar styling.**
This is a public snapshot, not a release certification. Check `git status` and
`git log --oneline -8` for changes since this baseline.

**Documentation review, December 23, 2026:** Claude reviewed the handoff at
`64d77f0`. No Python changed. New findings are under known limitations,
verification, and open questions for G1.

## Project purpose and objectives

Build a local research notebook for academic papers and a practical way to
learn Python. Help readers distinguish what a paper says from their own
questions, observations, and ideas. Keep reading and writing usable offline.
Export to Markdown for optional discussion **after** personal analysis. There
is no automatic upload, AI API, account system, hosting, or shared database.

## Current development phase

The Version 1.7 CLI remains usable alongside the PySide6 preview. The core
workflows for A through F are implemented. The broader design still includes
unfinished work, notably focus modes, persistent paper IDs, and crash recovery.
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
- **Reading:** embedded PDF and Notes, draggable splitter, navigation, zoom,
  bookmarks, external viewer, and separate extraction and search in PDF Text.
- **Library:** live matching across metadata, responses, notes, journal, and
  saved PDF text; match context, counts, combined filters, and sortable columns.
- **Dashboard:** status counts, reading progress, next steps, recent papers,
  and direct links to details, the PDF workspace, and new journal entries.
- **Tools:** local Markdown export with selectable papers and Save As; automatic
  and manual library backups, validated preview, and confirmed full replacement.

## Features under development

Milestone G is in planning, not implementation. Styling is still distributed
across inline Qt stylesheets. No shared theme module or settings screen exists
at this baseline. G1 is the next change, not an unfinished patch to recover.

## Known bugs and limitations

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

**Rerun at the baseline:** temporary source copies, synthetic JSON, isolated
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
readers, high contrast, 200% scaling, or real long-running sessions. Do not
assume compatibility with every legacy record, malformed PDF, or simultaneous
writer. Dark/system themes, crash recovery, and packaged installation are not
verified features. Use [release checks](DESIGN.md#checks-before-release).

## Architectural decisions and rationale

- Keep one library and share CLI helpers. `PROJECT_DIR` comes from the module
  path, not the shell's working directory. A missing library loads as an empty
  list. CLI startup may migrate old tags and write data.
- `refresh_library()` loads data; `display_library()` builds `paper_order`;
  `search_library()` hides rows. Map display rows back to original indexes
  before editing. Never use titles as unique keys or enable independent table
  sorting. Dashboard actions rely on references to the same paper objects.
- `QStackedWidget` preserves library state. Move one Notes editor between its
  tab and `QSplitter` to keep one draft and timer. `QSettings` holds local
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
| `6fb4e4d` | Approved G1-G7 design roadmap; documentation only. |
| `f3cd206` | Desktop backup creation, preview, validation, and protected restore. |
| `f3b4f9c` | Desktop Markdown export, selection, and remembered destination. |
| `be9ceef` | Dashboard and direct research actions. |
| `2d0dd57`, `609dbe0` | Combined filters, readable controls, search context, and sorting. |

## Planned features

After G1: G2 branding and collapsible sidebar; G3 adaptive dashboard and
library preview; G4 full notebook beside the PDF and focus modes; G5 settings,
About, keyboard access, and scaling; G6 data protection and cleanup; G7
end-to-end release testing. Contact and voluntary feedback links are planned
before public release. Version 2.0 targets Windows packaging. See DESIGN.md
for scope and deferrals; not every enhancement is a 1.8 release requirement.

## Recommended next development task

**G1: extract the My Library toolbar styles first.** Before writing code,
review the [four open questions](#open-questions-for-g1) with the owner in one
short decision round. Treat the recommendations as proposals, not approvals.
Then, in `MainWindow.__init__`,
locate `self.workspace.setStyleSheet`, `self.library_search`, the three
filter dropdowns, `self.clear_filters_button`, and `self.search_result_count`.
Capture the current light baseline. Introduce a small shared theme module
with named color roles and scoped Qt styling, keeping the toolbar as the
first consumer. Avoid styling every widget globally. Use the
[approved palette](DESIGN.md#adaptive-academic-futurism-palette).

### Open questions for G1

These need the project owner's decision. The approved palette is unchanged.

- **Borders:** the light border `#BEC4C9` has about 1.8:1 contrast on white. The
  toolbar's current `#687C89` has about 4.4:1. WCAG 2.2 AA asks for 3:1 where a
  border is needed to identify a control. The dark border has about 1.9:1 on its
  panel. Recommendation: add a separate, stronger control-border role.
- **Dark primary button:** white on `#007BDF` is about 4.3:1, below the 4.5:1
  minimum for normal text. Choose a different text or button color.
- **Scope:** toolbar styles share `self.workspace.setStyleSheet` with the page
  background, and the result count is dark text on that background. Include the
  My Library page background, heading, and result count in the slice.
- **Theme switching:** no control exists before Settings (G5). Recommendation:
  use a temporary development-only choice, and record how to remove it.

## Acceptance criteria for the next task

- The toolbar's shared roles and styles have one source. The light baseline
  remains recognizable. Exercise light, dark, and system choices for this
  slice without requiring a finished Settings screen.
- Search hint, entered text, dropdowns and expanded options, result count,
  focus, and enabled/disabled Clear All are readable. Check keyboard order
  and contrast on Windows; mark any environment you cannot check as pending.
- Search plus all three filters and sorting still work. Clear All resets
  search and filters, not sorting. Switching views preserves library state.
- No change to library data, file formats, CLI dependencies, or unrelated
  dialog styles. Record tested configurations and outstanding gaps here.

## Components to leave alone unless required

G1 should not require edits to `paper_library.py`, data migrations, validation,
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
Copy-Item main.py,paper_library.py -Destination $scratch
Copy-Item sample_papers.json -Destination (Join-Path $scratch 'papers.json')
& $python (Join-Path $scratch 'paper_library.py')
```

Exit the CLI with 17. For a GUI smoke test with isolated preferences, use the
same PowerShell session. Copy any new local modules such as `themes.py` too.

```powershell
Push-Location $scratch
try {
    @'
from pathlib import Path
import main, paper_library
from PySide6.QtCore import QSettings
from PySide6.QtWidgets import QApplication
assert Path(paper_library.PROJECT_DIR).resolve() == Path.cwd().resolve()
main.QSettings = lambda *args: QSettings(str(Path.cwd() / 'test.ini'), QSettings.IniFormat)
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
