# Noetic Margins

**Where reading becomes thinking.**

Design reference for the planned Windows interface, starting with Version 1.8.
Version 1.7 is the working command-line application. The features below are design
decisions, not a list of shipped capabilities.

## Purpose

Help researchers distinguish what a paper says from what they think about it.
Keep the source, personal observations, and developing questions easy to revisit.
Start with an empty local workspace. No accounts, hosting, shared database, or AI
API are required. Export for ChatGPT creates a local Markdown file for the user
to review and share manually. Nothing is uploaded automatically.

## Delivery order

1. **First working window:** Keep the CLI usable. Make the existing helpers safe
   to import without loading, migrating, or saving data or starting the menu.
   Build a PySide6 dashboard and read-only library using sample records.
2. **Working research sessions:** Add the paper workspace, creation, editing,
   duplicate warnings, research forms, search, and external PDF opening. Protect
   drafts and test save failures before using personal records.
3. **Workflow coverage:** Bring PDF text tools, Markdown export, backups, and
   restoration into the GUI. Test real reading and writing tasks before packaging.
4. **Further refinements:** Add embedded PDFs and the focus modes that require
   them, advanced recovery, and additional personalization in small increments.
   Package the tested Windows application for double-click launch in Version 2.0.

Keep calculations and data access separate from prompts, printing, and Qt
widgets. Reuse the existing JSON records and helpers. Avoid a second copy of
the library or a second implementation of matching and validation rules.

## Navigation and research

- **Sidebar:** Expand to icons and labels or collapse to labeled, keyboard-
  accessible icons with tooltips. Show the full wordmark or D1 symbol respectively.
  Keep Add Paper available throughout normal navigation.
- **Dashboard:** Show status counts, Continue Reading with the latest progress
  and next steps, and up to five recent additions. Offer direct access to the
  paper, its PDF when available, and its journal. Explain empty states.
- **Library:** Currently Reading, Reading List, and Completed filter the same
  library by `reading`, `to read`, and `read`. Browse a sortable list beside a
  paper preview. Expand the paper and return without losing selection or filters.
- **Research:** Provide Search, Research Journal, and Tags. Global search
  (`Ctrl+K`) and advanced search share the same matching logic. Show matched
  fields and journal entries. Plan excerpts and combined filters for status,
  year range, tags, author, date added, PDF availability, and search scope.
- **Tools:** Export for ChatGPT and Backup & Restore. Keep Settings and About
  at the bottom of the sidebar.

### Paper workspace

Keep title, author, status, and Open PDF above the tabs. Offer Overview,
Discovery, Reading Journal, Final Review, and PDF Text. On first open, start
at Discovery for unread papers, Reading Journal for active papers, and Final
Review for completed papers. Let users revisit any tab without changing status.
Optionally remember the last tab on later visits.

Use a scrollable notebook with multiline responses by default. Guided Review
shows one question at a time with progress, Previous, Next, and Skip. Both
modes edit the same draft. Switching modes must not discard or duplicate answers.
Keep Quick Add short, with optional details and overridable duplicate warnings.

### Adaptive focus modes

| Mode | Workspace | Main controls |
| --- | --- | --- |
| Reading | PDF only | Page navigation, search, zoom, external reader |
| Writing | Centered notebook with comfortable line lengths | Text size, editing, save status |
| Research | PDF and notebook side by side | Resizable divider, separate PDF zoom and text size |

- Use `F11` to toggle focus. Hide navigation and global search, but keep the
  paper title, save state, and a visible Exit Focus control. Keep failures visible.
- Let `Esc` dismiss the active dialog first, then exit focus. Restore the previous
  layout, reading position, and draft. Remember each mode's layout locally.
- Start with external PDF opening and Writing Focus. Until an embedded viewer
  and a readable PDF are available, explain why PDF modes are unavailable.
  Offer to locate a missing file without blocking notebook access.

## Visual identity

Academic Futurism: prioritize a calm reading surface, with geometric accents.
Use the flat D1 open-page N and bookmark, not a metallic finish. Credit MG
Designs in About and documentation. Final production icons are still pending.

| Element | Typeface |
| --- | --- |
| NOETIC and major headings | Orbitron SemiBold |
| Margins wordmark, quotations and intentional emphasis | Source Serif 4 Italic |
| Paper titles, questions and labels | Segoe UI Semibold |
| Navigation and controls | Segoe UI |
| Notes and journal prose | Source Serif 4 Regular |

### Cyber Academic palette

| Role | Light | Dark |
| --- | --- | --- |
| Workspace | `#F2F4F5` | `#05090D` |
| Sidebar | `#031D30` | `#031D30` |
| Sidebar text / accent | `#F2F4F5` / `#00D9EF` | `#F2F4F5` / `#00D9EF` |
| Statistics panel | `#DCECF9` | `#09273B` |
| Primary text | `#031D30` | `#F2F4F5` |
| Secondary text | `#475E70` | `#BEC4C9` |
| Primary action / text | `#006AC2` / white | `#00D9EF` / `#031D30` |

Reserve MG Designs blue and teal for secondary accents where contrast permits.
Use meaningful status labels and icons, never color alone.

## Preferences and accessibility

Show everyday settings first, with advanced options under Appearance, Reading,
Research, Data & Backups, and Accessibility. Store preferences locally.
Restore Defaults resets preferences only, never research data or backups.

- Start on the dashboard by default. Offer Resume Previous Workspace or Ask
  Each Time. Remember sidebar state, density, panel sizes, and collapsed sections.
  Restore documents, filters, journal position, and PDF page according to user choice.
- Offer light, dark, and system themes, Windows high contrast, stronger borders,
  larger controls, adjustable spacing, reduced motion, and comfortable or compact density.
- Respect Windows scaling. Provide independent interface and notebook presets
  from 100% to 200% in 25-point steps, fine adjustments, reset, and separate PDF zoom.
- Target applicable WCAG 2.2 AA criteria. Check contrast, reflow, focus visibility,
  accessible names, screen reader output, and logical keyboard order in actual widgets.
- Make essential tasks possible without a mouse. Provide a shortcut reference,
  remapping, conflict detection, defaults, and focus-accessible tooltips.

### Proposed shortcuts

| Keys | Action |
| --- | --- |
| Ctrl+N / Ctrl+S | Add paper / save immediately |
| Ctrl+K / Ctrl+F | Global search / find in current content |
| Ctrl+E / Ctrl+B | Export / toggle sidebar when not reserved by an editor |
| Ctrl+, | Settings |
| Ctrl+Plus / Ctrl+Minus / Ctrl+0 | Increase, decrease, or reset active view scaling |
| F11 / Esc | Toggle focus / dismiss the active layer |

Preserve standard editing shortcuts, including undo and redo.

## Saving and recovery

Save after idle time, on manual request, and before switching papers or tabs
or closing. Show pending, saving, saved, and failed states. On failure, keep
the draft, explain the problem, and allow retry. Do not silently navigate away.

Separate routine autosaves from recovery snapshots. Proposed starting values,
not final policy: save after three idle seconds, take scheduled backups every
30 minutes when changed, and retain 20 scheduled copies. Never automatically
prune manual backups or treat existing unclassified backups as scheduled.

Confirm destructive actions, back up before deletion or restoration, and
validate backups before applying them. Removing a paper must never automatically
delete its PDF. Library backups contain paths, not PDF files. Plan draft recovery,
a recycle bin, then paper history, journal recovery, and restoration previews.

## Checks before release

- Start with empty and older libraries. Confirm browsing does not write data.
- Complete a paper search, open a result, and return with filters intact.
- Switch editing and focus modes without losing text, reading position, or selection.
- Test keyboard-only operation, both themes, high contrast, and 200% scaling.
- Simulate a failed save and recover the draft. Test restoration on disposable data.
- Verify exports remain local and exclude PDF paths and extracted text.
