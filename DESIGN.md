# Noetic Margins

**Where reading becomes thinking.**

Design reference for the Version 1.8 Windows desktop preview. The [README](README.md)
describes what works today. The decisions below guide development; approval
does not mean every feature ships in 1.8.

## Purpose

Help researchers distinguish what a paper says from what they think about it.
Keep the source, personal observations, and developing questions easy to revisit.
Start with an empty local workspace. No accounts, hosting, shared database, or AI
API are required. Export for ChatGPT creates a local Markdown file for the user
to review and share manually. Nothing is uploaded automatically.

## Version 1.8 delivery order

The core workflows for A through F are working. G is underway, with the core features of G1 through G4 implemented.

- **A. Paper management:** Share the Add/Edit form, check duplicates, support
  status and attachment changes, protect drafts, and confirm deletion.
- **B. Notes:** Add a dedicated editor, autosave, and visible save states.
- **C. Reading workspace:** Read the PDF beside Notes, with zoom, page
  navigation, a saved divider position, and bookmarks by PDF path.
- **D. Library navigation:** Search, sort, and filter. Display rows map to
  library indexes; persistent paper identifiers are still planned.
- **E. Dashboard:** Add sidebar navigation, reading progress, and recent papers.
- **F. Export and recovery:** Export Markdown, manage and preview backups,
  and validate them before restoration. Crash recovery is still planned.
- **G. Design and testing:** Apply the visual identity and accessibility
  preferences. Test real reading and writing sessions before packaging.

Version 2.0 targets a packaged Windows application with double-click launch.
PDF annotations, page-linked notes, and note revision history can follow the
core reading workflow.

Keep calculations and data access separate from prompts, printing, and Qt
widgets. Reuse the existing JSON records and helpers. Avoid a second copy of
the library or a second implementation of matching and validation rules.

## Milestone G roadmap

**Next: finish G5.6A scroll focus indicators**, then review research forms and dialogs in G5.6B.
The 17 decisions below set direction. G7 is the release check, not a reason
to delay packaging for every optional enhancement.

| Stage | Work in order | How to check it |
| --- | --- | --- |
| G1 | **Complete.** Shared themes cover the desktop workflows. The sidebar selector saves the appearance in QSettings for reuse in G5. | Light and dark checked offscreen. Live System Default switching confirmed on Windows. |
| G2 | **Complete.** Branded sidebar with a full wordmark, compact D1 symbol, Lucide icons, and remembered layout. | Both layouts tested, including the 949/950 px boundary. Owner approved the visual result. |
| G3 | **Complete.** Adaptive dashboard, journal activity, and optional read-only My Library preview. | Checked resizing, selection after sorting and editing, and clearing after deletion or restore. |
| G4 | **Core complete.** Full notebook beside the PDF and three focus modes. | Preserve drafts, page, zoom, and layout when changing modes. |
| G5 | **In progress.** G5.1 small-screen layout, G5.2 Settings, G5.3 scaling, G5.4 About, and G5.5 shortcut defaults and reference are complete. Keyboard customization and accessibility controls remain planned. | Check keyboard-only use, high contrast, and saved preferences. |
| G6 | Address failed-save cleanup, draft recovery, stable paper IDs, and backup retention. | Simulate failures on disposable data and verify recovery before enabling any pruning. |
| G7 | Run the release checks below in complete research sessions. | Record blockers and defer nonessential refinements before Windows packaging. |

### Approved decisions

1. **Visual direction:** Refined Academic Futurism. Keep the reading surface calm and reserve futuristic accents for identity and navigation.
2. **Color:** Adaptive Academic Futurism with light, dark, and Windows system themes. Preserve original PDF colors.
3. **Typography:** Balance Orbitron headings, Segoe UI controls, and Source Serif 4 writing surfaces. Limit italics to intentional emphasis.
4. **Sidebar:** Group navigation into Workspace, Research, and Tools. Remember the user's preference for expanded or compact navigation.
5. **Dashboard:** Make returning to research the priority. Use clickable counts, Continue Reading, recent additions, and research activity rather than productivity scores.
6. **Library:** Pair the sortable table with an optional paper preview that adapts to available space.
7. **Paper Details:** Retain status-based opening tabs and keep identifying information visible.
8. **Focus:** Offer Reading, Writing, and Research modes with an F11 toggle.
9. **Research workspace:** Keep the PDF open beside the entire notebook, not just Notes.
10. **Search:** Add Ctrl+K global search and expandable filters using the library's matching logic.
11. **Settings:** Put everyday preferences first and group advanced controls by task.
12. **Accessibility:** Support independent text scaling, high contrast, keyboard navigation, and visible focus.
13. **Shortcuts:** Provide defaults and a reference first. Remapping and conflict detection can follow.
14. **Data protection:** Recover drafts, clean up failed saves, introduce stable identifiers, and distinguish manual from scheduled backups.
15. **Branding:** Use the flat D1 symbol, consistent outline icons, and MG Designs attribution.
16. **Release testing:** Test real reading and writing sessions, both themes, scaling, keyboard access, and recovery.
17. **About and feedback:** Provide version and privacy information in 1.8. Add voluntary contact and feedback options before public release.

## Navigation and research

- **Sidebar:** Expand to icons and labels or collapse to labeled, keyboard-
  accessible icons with tooltips. Show the full wordmark or D1 symbol respectively.
  Keep Add Paper available throughout normal navigation.
- **Dashboard (implemented):** At 850 px or more of dashboard viewport width,
  Continue Reading gets about 65% and the right column holds Recently Added
  and Recent Research Activity. Below that width the sections stack. Count
  shortcuts reset the search and filters; sidebar navigation preserves them.
  Recently Added lists up to five papers by date added. Activity lists up to
  five journal entries by recorded timestamp, regardless of reading status.
  View Journal overrides the usual status-based tab. Keep the full history
  in the journal rather than truncating the stored entry to its preview.
- **Dashboard (future):** Show the last PDF page when available and let users
  hide optional sections. Only include note edits if actual edit dates are
  recorded. Never infer them from the date a paper was added.
- **Library:** The optional read-only preview follows single-row selection.
  The resizable splitter places it beside the table at 850 px or wider and
  below the table otherwise. Remember visibility separately from orientation.
  Preserve the selected paper when sorting or editing. Clear the preview if
  filtering hides it. Clear selection and the current row before replacing
  the library so the next record cannot silently take the old one's place.
  Future status shortcuts should filter this same library, not duplicate it.
- **Research:** Provide Search, Research Journal, and Tags. Global search
  (`Ctrl+K`) and advanced search share the same matching logic. Show matched
  fields and journal entries. Plan excerpts and combined filters for status,
  year range, tags, author, date added, PDF availability, and search scope.
- **Tools:** Export for ChatGPT and Backup & Restore. Keep Settings and About
  at the bottom of the sidebar.

G2 keeps the navy sidebar and cyan selection marker in both themes. Workspace
and Tools group the current actions. Settings sits near the bottom of the sidebar.
Research navigation remains planned. About sits below Settings. The compact palette menu and
Settings share the sidebar's theme preference.

The sidebar is 250 px expanded or 64 px compact. Below 950 px window width,
force compact mode without changing the saved preference. At 950 px and above,
restore that preference and allow the toggle button or Ctrl+B. G3 sizes
content using the remaining workspace width. Full-screen focus hides the main navigation.

### Paper workspace

**Implemented:** Paper Details keeps the title, author, status, and PDF toggle
above a horizontal splitter. One viewer sits on the left and one notebook on
the right. Overview, Discovery, Notes, Reading Journal, Final Review, and PDF
Text stay together. Hiding the viewer gives the notebook the full width.
Keep the current toolbar and proportions; the owner approved the layout.

Normal opens start with the PDF hidden and select Discovery for unread papers,
Reading Journal for active papers, or Final Review for completed papers.
Read PDF shows the viewer with Notes selected. View Journal opens the journal
regardless of status. A missing or unreadable attachment disables the PDF
toggle, not the notebook. Remembering the last tab is a future option.

**Notes** is one continuous, freeform editor per paper. Read and write the
existing `paper["notes"]` field, treating a missing value as empty. Overview
can show a short read-only preview. Keep one draft across tabs and focus modes;
show pending, saving, saved, or failed beside the editor. A status change must
not clear the draft or replace it with an older copy from the Edit Paper form.

**Reading Journal** keeps timestamped sessions in `reading_journal`. A reader
can jot down an idea in Notes mid-paragraph and later record progress and next
steps in the journal. Neither action should create or overwrite the other.
Keep both in library search, backups, and Markdown exports.

Use a scrollable notebook with multiline responses by default. Guided Review
shows one question at a time with progress, Previous, Next, and Skip. Both
modes edit the same draft. Switching modes must not discard or duplicate answers.
Keep Quick Add short, with optional details and overridable duplicate warnings.

### Adaptive focus modes

**Implemented:** Focus reuses the existing viewer, splitter, and editors.
Show PDF and Hide PDF still work independently in ordinary Paper Details.

| Mode | Workspace | Main controls |
| --- | --- | --- |
| Reading | PDF only | Page navigation, zoom, external reader |
| Writing | Centered notebook with comfortable line lengths | Text size, editing, save status |
| Research | PDF and notebook side by side | Resizable divider, separate PDF zoom and text size |

- Use `F11` to toggle focus. Hide navigation and global search, but keep the
  paper title, save state, and a visible Exit Focus control. Keep failures visible.
- Let `Esc` dismiss the active dialog first, then exit focus. Restore the previous
  layout, reading position, and draft. Remember each mode's layout locally.
- Enter focus explicitly. Default to Research when a PDF is readable and no
  preference exists. Remember the chosen mode, separate Writing and Research
  editor sizes (12–28 px), and a Research divider independent of normal mode.
  Preserve the original tab, window geometry, PDF visibility, and divider on exit.
- Reuse `QPdfDocument`, `QPdfView`, and `QSplitter`. Keep PDF Text separate
  for searching extracted text.
- If the PDF is missing or unreadable, fall back to Writing without replacing
  the user's preferred mode. Attachment changes are made outside focus.
- **Open decision:** Native search on rendered pages is separate from PDF Text
  search. Its scope and scheduling are not settled.

### G5.1: Smaller displays

Paper Details requests 95% of available desktop width and 90% of height,
capped at 1200 × 750 logical pixels. Below 1100 px of available screen width,
stack page navigation above zoom and focus selection above workspace controls.
At 1100 px or more, keep each toolbar on one row. Choose the layout when the
toolbar is created, not on each window resize.

Manual zoom should preserve the page, not necessarily the exact position
within it. The four simulated display sizes passed the G5.1 checks. Live
monitor changes and Windows scaling still need separate verification.

## Visual identity

Refined Academic Futurism: prioritize a calm reading surface, with geometric accents.
Use the flat D1 open-page N and bookmark, not a metallic finish. Credit MG
Designs in About and documentation. The approved [D1 SVG](assets/icons/noetic-margins.svg)
renders at 40 logical pixels in compact mode, with a text N as a fallback.
The expanded wordmark pairs Orbitron with italic Source Serif 4. The remaining
type specifications below are design targets outside the sidebar.

| Element | Typeface |
| --- | --- |
| NOETIC and major headings | Orbitron SemiBold |
| Margins wordmark, quotations and intentional emphasis | Source Serif 4 Italic |
| Paper titles, questions and labels | Segoe UI Semibold |
| Navigation and controls | Segoe UI |
| Notes and journal prose | Source Serif 4 Regular |

Starting sizes at 100%: 22 px for NOETIC and page headings, 20 px for Margins,
18 px for section headings, 17 px for titles and research prose, 16 px for
questions, 15 px for navigation, 14 px for controls and tables, and 13 px for
supporting text. Scale these defaults rather than locking widget heights.

### Adaptive Academic Futurism palette

| Role | Light | Dark |
| --- | --- | --- |
| Workspace | `#F2F4F5` | `#05090D` |
| Sidebar | `#031D30` | `#031D30` |
| Sidebar text / accent | `#F2F4F5` / `#00D9EF` | `#F2F4F5` / `#00D9EF` |
| Research panels | `#FFFFFF` | `#101A22` |
| Primary text | `#031D30` | `#F2F4F5` |
| Secondary text | `#475E70` | `#BEC4C9` |
| Primary action / text | `#006AC2` / white | `#00D9EF` / `#031D30` |
| Selection accent | `#007E83` | `#00D9EF` |
| Decorative borders | `#BEC4C9` | `#354854` |
| Control borders | `#687C89` | `#80929E` |
| Keyboard focus | `#006AC2` | `#00D9EF` |
| Destructive actions | `#B42318` | `#FF7167` |

Check foreground and background contrast in each state before shipping.
Use meaningful status labels and icons, never color alone.

## Preferences and accessibility

### G5.2: Centralized Settings

The sidebar gear and `Ctrl+,` open the same scrollable dialog. Appearance
groups theme, sidebar layout, and library preview visibility. Reading & Research
groups preferred focus mode and independent Writing and Research editor sizes.
Reuse existing local preferences so Settings and quick controls stay in sync.

Edits stay in the form until Save. Restore Defaults requires confirmation and
changes only the current form values. Cancel can still discard the reset. Never
clear the entire settings store: bookmarks and divider positions live there too.

### G5.3: Typography and interface scaling

Settings stores independent Interface Scale and Notebook Scale presets from
100% to 200% in 25-point steps. Both default to 100%. Calculate sizes from
base values so repeated changes do not compound. Keep the sidebar and PDF
controls stable and PDF zoom independent. Focus editor sizes temporarily
replace notebook sizing rather than multiplying it.

Dashboard actions, statistics, filters, and preview buttons reflow according
to the space their labels need. Stack panels when width is limited. Give the
preview its own scroll area and reserve at least 160 logical pixels for the
table so the preview cannot crowd out the paper list.

### Planned preferences and accessibility

Extend the current dialog as features become available. Keep everyday choices
first and group advanced controls by task, including Data & Backups and Accessibility.

- Start on the dashboard by default. Offer Resume Previous Workspace or Ask
  Each Time. Remember sidebar state, density, panel sizes, and collapsed sections.
  Restore documents, filters, journal position, and PDF page according to user choice.
- Offer light, dark, and system themes, Windows high contrast, stronger borders,
  larger controls, adjustable spacing, reduced motion, and comfortable or compact density.
- Check native Windows scaling and multiple monitors. Fine adjustments beyond the presets remain planned.
- Target applicable WCAG 2.2 AA criteria. Check contrast, reflow, focus visibility,
  accessible names, screen reader output, and logical keyboard order in actual widgets.
- Make essential tasks possible without a mouse. Provide a shortcut reference,
  remapping, conflict detection, defaults, and focus-accessible tooltips.

### G5.6A: Accessible names and keyboard focus

Use accessible names for the library controls and object names for styling.
Paper Details suppresses the native inner outline on tabs and buttons because
it crossed the labels on Windows. Keep a visible themed focus cue on each.

The current scroll rule targets only the preview. Reserve a transparent border
on both `previewScroll` and `aboutScroll` and change only its color on focus
so layout stays stable. Verify both themes before closing this item.

### G5.5: Keyboard shortcuts

The [main-window shortcuts](README.md#keyboard-shortcuts) share one registry.
Reject duplicate sequences there. Pause Add Paper, Export, and Toggle Sidebar
in editable fields. Keep PDF Text search and focus mode local to Paper Details.
Use arrow keys within the library table and Tab to leave it.

F1 and the sidebar keyboard icon open one read-only reference. Generate the
main list from registered keys and labels. Update the contextual sections
manually when those bindings change. Use Lucide Keyboard and Info for
Shortcuts and About to match the rest of the sidebar.

### Proposed shortcuts

Context-aware Ctrl+S and active-view scaling with Ctrl+Plus, Ctrl+Minus,
and Ctrl+0 remain proposals. Preserve standard editing shortcuts, including
undo and redo, when adding remapping or new bindings.

## About, support, and feedback

- **G5.4 implemented:** The sidebar, compact information icon, and Settings
  open one scrollable About dialog. The window that launched it is the parent
  so Settings can stay open with its unsaved choices intact. Use the existing
  logo, theme, and interface scale. Show the preview version, mission, MG Designs
  credit, local storage and sharing practices, and open-source acknowledgments.
  Place **Development Transparency** between privacy and acknowledgments.
  Credit OpenAI Codex for development assistance and distinguish that help
  from the app's local file export, which does not call an AI service.
- **Before public release:** Add verified repository and support links for bug
  reports, feature requests, general feedback, and developer contact. Consider
  GitHub Issues and a dedicated email address. Label public channels clearly.
  Let users review and copy the version and basic diagnostics themselves.
- **Later, only if useful:** Consider an integrated feedback form. Never
  automatically send papers, notes, personal information, or library contents.
  No hosting or account system is required for the planned links.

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

- Open a paper with existing notes, write beside its PDF, switch to the journal,
  and return. Verify the draft, PDF page, and zoom survive. Reopen after saving
  and verify both the notes and the separate journal entry.

- Start with empty and older libraries. Confirm browsing does not write data.
- Complete a paper search, open a result, and return with filters intact.
- Switch editing and focus modes without losing text, reading position, or selection.
- Test keyboard-only operation, both themes, high contrast, and 200% scaling.
- Simulate a failed save and recover the draft. Test restoration on disposable data.
- Verify exports remain local and exclude PDF paths and extracted text.
