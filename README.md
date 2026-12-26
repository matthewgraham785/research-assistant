# Research Assistant

A local Python research workspace for academic papers. Use the Noetic Margins desktop preview or the command line to add and edit papers, record why you chose them, keep a reading journal, and write your final reviews. Both interfaces can search across your library, including your notes and saved PDF text.

## Project Goal

This project is part of my journey learning Python and preparing for graduate study in Human-Centered Artificial Intelligence.

The project began as a paper library manager. It now helps me organize papers, write my own analysis, and revisit questions across reading sessions. I can choose what to share with ChatGPT using a Markdown export. Direct AI integration is not planned.

The guiding principle is: think first, let AI assist second.

## How I'm Learning Python

I started this project as a Python beginner because I wanted to learn by building a tool I'd actually use. I decide what I want the app to do, write the Python in VS Code, and try each feature myself.

I use OpenAI Codex as a guide. It explains Python concepts, provides code that I paste into VS Code, reviews my changes, helps me debug, and runs tests. I also ask Codex to draft and update this README and my private development log. I review those updates and handle the Git commits myself.

My goal is to be able to explain how the code works, why I made each decision, and what I learned when something went wrong.

## Long-Term Vision

### Phase 1: Research Workspace

Each paper has space for my own analysis:

- Research problem
- Why it matters
- Main finding
- Connection to my interests
- Future research
- Questions it made me ask
- Ideas it sparked
- One sentence takeaway

### Phase 2: PDF Integration

The app links papers to local PDFs, checks file paths, and lets you preview and save extracted text separately from your notes.

### Phase 3: Windows Desktop Workspace

I can now read an original PDF and take notes beside it without switching windows. The desktop preview uses the same local library as the command line. I'll test the remaining workflow with real papers before packaging the app for Windows.

## Current Features

New papers automatically record the local date they were added (`YYYY-MM-DD`). Paper details and Markdown exports show this separately from the publication year. Older records without a date show `Unknown`.

### DOI and source URL

Both fields are optional. Enter them when adding a paper, or use **5. Edit paper** and choose **8. DOI** or **9. Source URL**. Press Enter at the value prompt to leave a field blank or clear its current value.

- **DOI:** The app stores `DOI: 10.1234/Example` and `https://doi.org/10.1234/Example` as `10.1234/example`. It also accepts HTTP and older `dx.doi.org` links. This standardizes the text without checking whether the DOI exists.
- **Source URL:** Paste the page where you found the paper. The app trims surrounding spaces and preserves capitalization.

Paper details and Markdown exports show `Not provided` for blank or missing values. Older backups still work. When present, both fields must be strings.

### Duplicate warnings

**1. Add paper** checks for a matching nonblank DOI first. If none matches, it checks for the same title and publication year. Title matching ignores capitalization and surrounding spaces but keeps punctuation.

If a match is found, the app shows the existing paper and explains why it matched. Type `yes` to save a separate copy. Press Enter or answer `no` to cancel without changing the library or creating a backup.

### Search papers

1. Choose **3. Search papers** and enter a word or phrase. Search ignores capitalization and checks titles, authors, tags, DOIs, source URLs, personal notes, discovery and research answers, reading journals, and saved PDF text.
2. Each matching paper appears once with its title, publication year, and author. **Matched in** lists every matching field. For example, `Main Finding, Journal Entry 2: Questions` points to both a review answer and a specific reading session.
3. Enter the number beside a result to open that paper's full details. Use the number in the search results, not the full library. Press Enter without a search term or selection to cancel.

To include a PDF's contents, first use **14. Preview PDF text** and save the extraction.

### Reading dashboard

Choose **9. Reading dashboard** to see the library total and counts for each reading status.

- **Currently Reading** shows each active paper's title, author, and latest journal entry's date, progress, and next steps. Papers without a journal entry still appear.
- **Recently Added** shows up to five papers, newest first. Papers without a date added are omitted from this section. For papers added on the same day, the last one added appears first.

Numbering continues across both sections. Enter a number to view the paper's full details, or press Enter to cancel. If a paper appears in both sections, either number opens the same record.

### Library workflow

- Use **1. Add paper** to enter the title, author, year, tags, and reading status. Notes, PDF paths, DOIs, and source URLs are optional.
- Choose **11. Review paper** for three discovery questions (`to read`), a new Active Reading Journal entry (`reading`), or eight final review questions (`read`).
- Each reading session adds a dated entry. Skip any prompt with Enter. Skipping all six leaves the journal unchanged. Use **2. View library** to revisit entries even after finishing the paper.
- Save papers to a JSON file
- Load saved papers when the program starts
- View the full paper library
- View organized details for one paper, including paper info and research notes
- View the saved PDF path for a paper
- Show whether a saved PDF path exists on the local computer
- List papers with blank or missing PDF paths
- Open a linked PDF in the default Windows reader
- Display research notes from one shared research-field list
- Pause after output-heavy actions so results are easier to read
- Store a research problem for each paper
- Store the main finding for each paper
- Store how each paper connects to my interests
- Store future research suggested by each paper
- Store questions each paper raises
- Store ideas each paper sparks
- Store a one sentence takeaway for each paper
- Store why each paper matters
- Cancel adding a paper before saving it
- Review a paper through a guided research-question workflow
- Show progress through the review wizard questions
- Use one shared review-question list for the wizard question order
- Skip review questions without erasing existing answers
- Edit existing papers
- Edit fields through a refactored editable-fields menu
- Edit a paper's saved PDF path
- Build research edit options from the shared research-field list
- Use the paper-selection helper when editing papers
- Reuse paper-selection logic with a helper function
- Use clearer helper parameter names and prompts
- Use clearer prompt wording when viewing papers
- Use the paper-selection helper when viewing paper details
- Delete papers
- Confirm before deleting a paper
- Reuse confirmation logic with a helper function
- Use the paper-selection helper when deleting papers
- Filter papers by reading status
- Filter papers by exact tag
- Filter papers by publication year
- List all tags in the library
- Validate publication year and reading status input
- Support multiple tags per paper
- Upgrade older tag records at startup. Migration saves the library once if any records change and skips saving otherwise.
- Save changes to `papers.json.tmp` before replacing `papers.json`. If writing or replacing fails, the previous library stays intact. The next successful save overwrites any leftover temporary file.
- Before replacing an existing library, save a timestamped copy of the previous `papers.json` in `backups/`. If copying fails, the original stays in place. The first save has no previous version to copy.

Backups include notes, journal entries, saved PDF text, and PDF paths. Keep separate copies of the PDF files themselves. Git ignores `backups/`, and the app currently keeps all copies.

### Restore a backup

1. Choose **15. Restore backup** and select a numbered file, newest first. Press Enter without a number to cancel.
2. Check the filename and paper count. The app rejects unreadable files and invalid records before asking for confirmation.
3. Type `yes` to **replace the entire library**, not merge it. A backup with zero papers will empty the library. Any other answer cancels.

The app backs up the current library before replacing it. After a successful restore, press Enter and choose **2. View library** to check the result. Choose **17. Exit** to quit.

### Export for ChatGPT

1. Choose **16. Export for ChatGPT**. Enter one paper number, several separated by commas (for example, `3, 1, 5`), or `all`. Press Enter without a selection to cancel.
2. Open the timestamped Markdown file in `exports/`. Papers appear in selection order, with duplicates removed. In VS Code, press **Ctrl+Shift+V** to preview it.
3. Review the file for private material before sharing it. To discuss your analysis, attach the file to a ChatGPT conversation yourself. No API key is needed, and the app uploads nothing.

Each paper includes its title, author, publication year, date added, DOI, source URL, reading status, tags, discovery responses, reading journal, research answers, and personal notes. The export skips unanswered questions and excludes PDF files, paths, and extracted PDF text. Git ignores `exports/` by default.

## How To Run

Install `pypdf` once using the same Python environment you use to run the app.

```bash
python -m pip install pypdf
```

Start the app from the project folder.

```bash
python paper_library.py
```

Run the command above from the project folder. The app loads and saves `papers.json` beside `paper_library.py` regardless of the launch folder.

The app stores its saved paper library in:

```text
papers.json
```

`papers.json` is local working data and is ignored by Git so personal research notes do not get committed. A public example file is included at:

```text
sample_papers.json
```

Local PDF files can be stored in:

```text
pdfs/
```

The `pdfs/` folder is included in the repository with a placeholder file, but actual PDF files inside it are ignored by Git.

When adding or editing a paper, a project-relative PDF path such as this is recommended:

```text
pdfs/example-paper.pdf
```

The app resolves relative PDF paths from the folder containing `paper_library.py`. Absolute paths still work. A "Found" result means the path points to a file. The app does not check its PDF contents yet.

### Open a PDF on Windows

1. Place the PDF in `pdfs/`. Copying a file there does not create a library entry.
2. Enter the path during **1. Add paper**, or use **5. Edit paper** and select **7. PDF Path**. You can type a relative path such as `pdfs/Test Paper.pdf` or paste the result of **Copy as path** from Windows File Explorer. Both options remove surrounding double quotes and preserve spaces in filenames.
3. Choose **13. Open PDF** and select the paper. Windows opens the file in your default PDF reader.

### Preview PDF Text

Choose **14. Preview PDF text** and select a paper. The terminal displays up to 1,000 characters. Enter `yes` to save the full extraction in the paper's `extracted_text` field in `papers.json`, replacing any earlier extraction. Any other response leaves the saved text unchanged. Your research notes stay separate.

Changing or clearing a paper's PDF path removes its saved extraction and keeps your notes. Use option 14 to save text from the new PDF. If you replace a file at the same path, use option 14 again to refresh the saved text.

Image-only scans may have no extractable text. The preview does not perform optical character recognition (OCR).

## Data Shape

Quick Add saves only the basic fields through `pdf_path`. This example also includes research fields added later through review or editing.

```json
{
  "title": "Example Paper",
  "author": "Author Name",
  "publication_year": 2026,
  "date_added": "2026-12-17",
  "doi": "10.1234/example",
  "source_url": "https://example.org/Article",
  "tags": ["hci", "ai", "research"],
  "status": "reading",
  "notes": "My notes about the paper",
  "pdf_path": "D:\\research-assistant\\pdfs\\example-paper.pdf",
  "research_problem": "The problem this paper is trying to address",
  "main_finding": "The main result or conclusion from the paper",
  "connection_to_interests": "How this paper connects to my interests",
  "future_research": "Future research this paper suggests",
  "questions": "Questions this paper made me ask",
  "ideas_sparked": "Ideas this paper sparked for my own thinking or future projects",
  "one_sentence_takeaway": "The main idea I want to remember",
  "why_it_matters": "Why this paper matters to the research area or to my interests"
}
```

## Skills Practiced

- Python variables
- Strings and numbers
- Lists and dictionaries
- Functions
- Loops
- Conditional logic
- User input
- Input validation
- JSON file storage
- Basic search and filtering
- Searching across research notebook fields
- Refactoring long conditions into lists and loops
- Refactoring repeated menu logic with dictionaries and tuples
- Tracking loop progress with `enumerate()`
- Tuple unpacking in loops
- Tuple unpacking values from dictionaries
- Using a shared constant for reusable project structure
- Reusing shared field lists to reduce repeated display code
- Reusing shared field lists to reduce repeated search code
- Building dictionaries step by step
- Canceling a workflow with `None`
- Comparing saved paper data to user input
- Adding new fields to dictionaries
- Adding a first PDF attachment field
- Resolving relative paths with `os.path.join()` and checking files with `os.path.isfile()`
- Filtering records based on file path checks
- Displaying optional saved data with `.get()`
- Refactoring with helper functions
- Returning selected data from helper functions
- Removing selected items from lists
- Confirming destructive actions before changing saved data
- Boolean return values
- Using `not` to check for a false result
- Data migration
- Git and GitHub version control

## Version Roadmap

- Version 1.0: Research Workspace
- Version 1.1: Research Review Wizard
- Version 1.2: PDF attachment support
- Version 1.3: PDF text extraction
- Version 1.4: Research lifecycle (Quick Add, Paper Discovery, Active Reading Journal, and final review)
- Version 1.5: Data reliability, automatic backups, and restoration
- Version 1.6: Export selected papers and research notes to Markdown for ChatGPT
- Version 1.7 (complete): Dates added, DOIs, source URLs, duplicate warnings, numbered search results with match details, and an interactive reading dashboard
- Version 1.8 (in progress): Build the Noetic Margins desktop interface with PySide6
- Version 2.0 (planned): Package the tested GUI as a Windows desktop application

### Version 1.8 milestones

The desktop preview lets you search and sort your library, read a PDF beside your full research notebook, and return to the page where you stopped.

| Milestone | Progress and plans |
| --- | --- |
| A. Paper management | **Complete.** Add, edit, and delete papers with draft warnings, confirmation, and automatic backups. |
| B. Notes | **Complete.** Edit personal notes with automatic saving, a manual save button, and a visible save status. |
| C. Reading workspace | **Complete.** Read and write side by side with page navigation, zoom, a saved divider position, and a bookmark for each PDF. |
| D. Library navigation | **Complete.** Search, see where matches occur, sort columns, and combine status, tag, and year filters. |
| E. Dashboard | **Complete.** Resume reading, open papers, and add journal entries from the dashboard. |
| F. Export and recovery | **Complete.** Export selected papers to Markdown, create and preview backups, and restore the library. |
| G. Design and testing | **In progress.** G5.1–G5.5 added small-screen layouts, centralized Settings, independent interface and notebook scaling, an About dialog, and keyboard navigation with a shortcut reference. |

### Next: Accessibility and keyboard customization

The [design roadmap](DESIGN.md#milestone-g-roadmap) also covers preferences, accessibility, data protection, and release testing. Contact and feedback links are planned before public release. Windows packaging remains the Version 2.0 goal.

## Noetic Margins GUI Preview

### Make room for reading

Choose **Collapse Sidebar** or press **Ctrl+B** to switch between labels and icons. Hover over an icon to see its name. In compact mode, use the palette icon to change **Appearance** and the expand icon below the logo to bring the labels back.

The app remembers your choice. Below 950 pixels wide, the window automatically switches to icons and disables expansion. Widen the window to restore your preferred layout.

The MG Designs identity pairs the Noetic Margins wordmark with an open-page N and bookmark. Orbitron, Source Serif 4, and Lucide icons are bundled for offline use. Keep the `assets` folder beside `main.py`. See the [asset licenses](assets/licenses).

### Manage local settings

Choose **Settings** near the bottom of the sidebar, click the gear in compact mode, or press **Ctrl+,** (Control and comma) in the main window.

| Setting | Choices | Default |
| --- | --- | --- |
| Theme | System Default, Light, Dark | System Default |
| Sidebar | Expanded or Compact | Expanded |
| Library Preview | Visible or Hidden | Visible |
| Interface Scale | 100%, 125%, 150%, 175%, 200% | 100% |
| Notebook Scale | 100%, 125%, 150%, 175%, 200% | 100% |
| Preferred Focus | Research, Reading, or Writing | Research |
| Writing Text Size | 12–28 px | 16 px |
| Research Text Size | 12–28 px | 16 px |

To make your notes easier to read without enlarging buttons, raise **Notebook Scale** and leave **Interface Scale** at 100%. Writing and Research Focus use their own editor sizes. Leaving focus restores the notebook size. PDF zoom is separate.

At larger interface sizes, dashboard actions and library filters can wrap into fewer columns. The library preview scrolls independently. Choose **Hide Preview** for more table space.

**Save** applies your choices and remembers them on this computer. **Cancel** discards changes made in the dialog. To reset the preferences in this dialog, choose **Restore Defaults**, confirm, then choose **Save**. This leaves your papers, PDFs, notes, backups, bookmarks, and divider positions alone.

The sidebar can still collapse automatically in a narrow window. A paper without a readable PDF still opens in Writing Focus when you enter focus. Neither fallback replaces your preference.

### Keyboard accessibility

My Library gives assistive technology names for search, all three filters, the paper table, and the preview. Paper Details uses themed focus borders instead of the extra Windows outline that overlapped tab and button text.

Known limitation: keyboard focus can be hard to see in the library preview and About scroll areas.

### Keyboard shortcuts

Choose **Shortcuts** (the keyboard icon) or press **F1** in the main window to see the reference. Press **Esc** to close it.

| Keys | Main window action |
| --- | --- |
| Ctrl+N | Add a paper |
| Ctrl+K | Open My Library and select the current search text |
| Ctrl+E | Export for ChatGPT |
| Ctrl+B | Toggle the sidebar when the window is wide enough |
| Ctrl+, | Open Settings |

Ctrl+N, Ctrl+E, and Ctrl+B pause while you type in an editable field. In the library table, use **Up/Down** to select a paper, **Enter** to open it, and **Tab** or **Shift+Tab** to leave the table. Double-click still works.

### About Noetic Margins

Choose **About** below Settings in the sidebar, use the information icon in compact mode, or scroll to **About Noetic Margins** in Settings. The dialog shows the preview version, MG Designs credit, how the app handles local data and exports, and open-source acknowledgments.

**Development Transparency** explains how OpenAI Codex helped me build Noetic Margins. The app itself has no built-in AI service. **Export for ChatGPT** creates a local Markdown file for you to review and share yourself.

Use **Page Down** to read more at larger text sizes. Choose **Close** or press **Esc** to return. Opening About from Settings leaves your unsaved choices in place.

### Choose an appearance

Use **Appearance** in the sidebar to choose **Light**, **Dark**, or **System Default**. System Default follows Windows, even when you change the Windows theme while the app is running. The app remembers your choice the next time you open it.

The theme applies to the dashboard, library, paper forms, research tabs, PDF controls, search highlights, and app dialogs. The PDF pages keep their original colors.

### Resume work from the dashboard

The desktop app opens on **Research Dashboard**. Select **To Read**, **Reading**, or **Completed** to see papers with that status in My Library. **Total Papers** shows the entire library. These shortcuts clear previous searches and filters so the list matches the count. To keep your current search and filters, switch views using the sidebar instead.

On wide screens, recent papers and research activity appear beside **Continue Reading**. When space is limited, they move below it. Expanding or collapsing the sidebar can also change the layout.

- **Continue Reading** lists papers marked Reading. Each paper shows the latest journal entry's date, progress, and next steps when available. Choose **Add Journal Entry** to record a session and refresh the dashboard.
- **Recently Added** shows up to five papers with a date added, newest first.

In either section, **Open Paper** opens Paper Details on the tab for that paper's reading status. **Read PDF** opens the PDF at your last saved page with **Notes** selected in the notebook. The button is disabled if the attachment is missing or the path doesn't end in `.pdf`.

**Recent Research Activity** shows the five newest dated journal entries across all papers, including completed ones. Each preview shows reading progress or, if that's blank, next steps. Choose **View Journal** to open that paper's full Reading Journal. Personal note edits aren't included.

### Export selected papers for ChatGPT

1. Choose **Export for ChatGPT** in the sidebar. The picker lists the whole library in its current sort order, even if My Library has active filters.
2. Search by title, author, or year and check the papers you want. **Select All** checks visible results. Changing the search keeps earlier selections, including hidden ones. Check the total before exporting, or use **Clear Selection** to start over.
3. Choose **Export**, then pick a folder and filename. The app suggests a timestamped Markdown filename and adds `.md` if omitted. Canceling Save As keeps your selections.

The first export defaults to `exports/`. The app remembers the folder after a successful save and falls back to `exports/` if that folder is missing. If you save elsewhere in the repository, check Git's staged files before committing.

Nothing is sent to ChatGPT automatically. Review the file before sharing it. It includes your notes, journal entries, and research responses, but excludes PDFs, PDF paths, and extracted text. See [Export for ChatGPT](#export-for-chatgpt) for the full field list and command-line instructions.

### Manage and restore backups

Open **Backup & Restore** in the sidebar. Choose **Create Backup** to copy the saved library, **Open Folder** to view the files, or **Refresh** to update the list. Backups include PDF paths and extracted text, but not the original PDF files. Keep separate copies of those files.

**Restoring replaces the entire library.** It does not merge papers. Restoring an empty backup clears the library.

1. Select a backup and choose **Preview Backup**. Check the filename, paper counts, and up to five sample titles. Previewing leaves your library unchanged.
   If you see **Invalid Backup**, the app will not restore that file. One paper with a missing or unfamiliar reading status is enough to cause this, even though My Library can display that paper.
2. Choose **Restore Backup**. The app validates the file again. Compare the current and backup paper counts before choosing **Yes**. The default, **No**, cancels the restore.
3. After confirmation, the app checks for changes to the saved library and backs up the existing file before replacing it. If the library has changed or the protective backup fails, restoration stops. A successful restore refreshes My Library, the dashboard, and the backup list.

### Search, filter, and sort My Library

**My Library** loads papers from the same `papers.json` file the command-line app uses. The read-only table shows title, author, publication year, and reading status. The labels **To Read**, **Reading**, and **Completed** leave the stored status values unchanged.

Type a word or phrase in the search box. Results update as you type and ignore capitalization. Search checks titles, authors, tags, DOIs, source URLs, personal notes, Discovery and Final Review answers, journal entries, and saved PDF text.

- Choose a reading status, tag, or publication year to narrow the list, with or without a search term. Papers must match every active filter. Tag and year options come from your library.
- The count shows how many papers match out of the full library. A paper counts once even if the phrase appears in several fields.
- **Matched In** lists the fields where your search term appears. Hover over a cell to see the full list. Clearing the search box hides this column but keeps your filters active.
- Click **Title**, **Author**, **Year**, or **Status** to sort. Click the same heading again to reverse the order. Status starts with **To Read**, then **Reading**, then **Completed**.

Choose **Clear All** to remove the search term and all filters without changing your sort order. Sorting changes only the display, not the order in `papers.json`.

### Preview a paper in My Library

Click a row or use the up and down arrow keys in the table. **Paper Preview** shows the citation, reading status, and available details such as tags, DOI, source URL, takeaway, personal notes, and the latest journal progress and next steps. You can copy text from the preview. Open the paper to edit it.

- Choose **Open Paper** for full details or **Read PDF** for the PDF workspace. The PDF button is disabled when the attachment is missing or the path doesn't end in `.pdf`.
- Drag the divider to resize the preview. It moves below the table when space is limited. **Hide Preview** gives the table the full workspace. Choose **Show Preview** to bring it back. The app remembers this choice.
- Sorting keeps the same paper selected. If a filter hides that paper, the preview clears. Deleting the paper or restoring a backup also clears the selection.

### View paper details

Double-click any cell in a paper's row to open **Paper Details**. The title, author, and reading status stay visible above the tabs.

Paper Details opens at a size based on the available desktop space. On narrower screens, the PDF and focus toolbars use two rows so you can reach the controls without widening the window.

The opening tab follows the paper's reading status: **To Read** opens Discovery, **Reading** opens Reading Journal, and **Completed** opens Final Review. Papers with missing or unfamiliar statuses open Overview. Switching tabs doesn't change the status.

**Overview** shows the publication year, date added, DOI, source URL, tags, PDF path, and personal notes. Scroll to read long notes or select and copy text. Missing details appear as "Not provided" and empty notes as "No notes yet."

### Write personal notes

Open **Paper Details > Notes** to write or revise the paper's existing personal notes. Use **Reading Journal** instead when you want a separate dated entry for each reading session.

Notes save automatically three seconds after your last change, even if you switch tabs. Choose **Save Notes** to save immediately. The status changes from **Unsaved changes** to **Saved** after a successful save.

If you see **Save failed**, your draft stays in the editor. Copy it before closing if you need to reload the library. Wait for **Saved** before opening **Edit Paper**.

### Edit a paper

Choose **Edit Paper** above the tabs to update citation details, tags, reading status, personal notes, or the PDF path. Missing statuses appear as **Not specified**. Editing another field preserves a missing or unfamiliar status unless you explicitly choose a new one.

**Save Changes** checks for duplicates against other papers and backs up the previous library before saving. The library and Paper Details update immediately without switching tabs or discarding open Discovery or Final Review drafts. A new reading status determines the opening tab the next time you open the paper.

Changing or clearing the PDF path removes the saved text extraction, not the original PDF. The date added, journal entries, and research responses stay intact.

### Protect unsaved work

If you cancel or close a changed Add Paper, Edit Paper, or Add Journal Entry form, the app asks before discarding your work. In the warning, **Cancel** keeps your draft and is the default. **Discard** drops the changes.

Closing Paper Details checks Notes, Discovery, and Final Review together, even when those tabs are hidden. While the warning is open, Notes waits to save. **Cancel** keeps the window open and lets autosaving resume. **Discard** drops all unsaved changes in that window. It cannot undo an earlier save.

Discovery and Final Review still require manual saving. Switching tabs keeps those drafts, and canceling an edit checks only that tab.

### Delete a paper

In **Paper Details**, choose **Delete Paper**. Save or discard unfinished Discovery and Final Review responses first. Check the title in the confirmation and choose **Yes** to delete. **No** is the default.

Deletion removes the library record, including notes, research responses, journal entries, and extracted text. **The original PDF stays on disk.** If the app detects an external library change or cannot create the backup, it stops without deleting the record. After a successful deletion, Paper Details closes and the library refreshes. To recover a record, see [Manage and restore backups](#manage-and-restore-backups). Restoration replaces the whole library, not just one paper.

### Read beside the full notebook

In **Paper Details**, choose **Show PDF** to see the original pages, figures, and tables beside the current notebook tab. You don't need to extract text first. You can also choose **Read PDF** from the dashboard or library preview to start with the PDF visible and **Notes** selected.

- Switch among **Overview**, **Discovery**, **Notes**, **Reading Journal**, **Final Review**, and **PDF Text** without closing the PDF or losing your place. For example, compare a figure with your review answers, then record your next steps in the journal.
- Choose **Hide PDF** for a full-width notebook. **Show PDF** brings the document back. Notes continue to autosave when you switch tabs.
- Drag the divider to give either side more space. The app remembers the layout across papers and restarts.
- Scroll or use **Previous Page** and **Next Page**. The counter shows the current page and total pages.
- Use **+** and **-** to zoom from 25% to 400% while staying on the current page.
- Choose **Fit Width** to fill the reader horizontally or **Fit Page** to see a whole page. In either mode, the zoom percentage updates as you resize the window.

When you reopen the PDF, the app returns to the last page you viewed, not the exact spot on that page. Bookmarks use the PDF's file path. Two papers linked to the same file share a bookmark. Moving or renaming the file gives it a new path, so reading starts on page one.

The app stores bookmarks and the divider position in local settings, separate from `papers.json` and library backups.

If the button says **PDF Unavailable**, you can still use the notebook. Choose **Edit Paper** to attach a readable PDF. Saving a changed PDF path refreshes the reader without closing Paper Details.

### Work in full screen

In **Paper Details**, choose **Focus** or press **F11**. Use the mode selector to switch without closing the paper. The title and save status stay visible.

| Mode | What you can do |
| --- | --- |
| Reading Focus | Give the PDF the full workspace. Navigate pages, adjust zoom, or choose **Open Externally**. |
| Writing Focus | Work in the centered notebook without the PDF. All six tabs remain available. |
| Research Focus | Read the PDF and use the notebook side by side. Drag the divider without changing your ordinary layout. |

The first time you enter focus with a readable PDF, the app selects Research Focus. It remembers your last mode choice and separate editor text sizes for Writing and Research. If the PDF is missing or unreadable, Writing Focus remains available. Exit focus and use **Edit Paper** to change the attachment.

Choose **Exit Focus** or press **F11** to return to your previous tab and layout. **Esc** exits focus unless a dialog or search field handles it first. Switching modes keeps your draft open; it doesn't replace saving your responses.

To search extracted text, use **PDF Text** in Writing or Research Focus. Search directly on the rendered PDF pages isn't available.

### Read and search PDF text

Open **Paper Details > PDF Text** to read or copy saved text, even if the original PDF is no longer available. The viewer is read-only.

- **Open PDF** opens the attached file in your default Windows PDF reader.
- **Extract Text** reads the attached PDF and saves its text to the library. Image-only scans may require OCR, which the app doesn't perform.
- **Refresh Text** extracts the text again after confirmation. The app backs up the previous library before replacing it. Canceling, a failed extraction, or an empty result leaves the saved text intact.

Press **Ctrl+F** on the PDF Text tab and type a word or phrase. Search ignores capitalization. The counter shows your position among the matches. The current match is bold on bright cyan; other matches appear in light teal.

With the search field focused, press **Enter** for the next match, **Shift+Enter** for the previous one, or **Esc** to clear the search and return to the text. **Next** and **Previous** wrap around at either end.

### Edit Discovery and Final Review responses

In **Paper Details**, choose the tab that fits your reading session:

- **Discovery** has three questions about why the paper caught your attention, what you hope to learn, and how it connects to your interests.
- **Final Review** has eight numbered questions about the research problem, why it matters, the main finding, connections to your interests, future research, questions and ideas the paper sparked, and your one-sentence takeaway.

1. Choose **Edit Responses**. The editor opens at the first answer. You can answer as many questions as you like or clear a previous answer.
2. Use **Tab** and **Shift+Tab** to move between questions. **Enter** starts a new line within an answer. Save and Cancel stay visible while you scroll.
3. Choose **Save Responses** to back up the previous library, save your answers, and return to reading mode. **Cancel** asks before discarding changed answers. Blank answers appear as "Not answered yet."

Saving one tab leaves the other tab's answers intact. If the save fails or the app detects that the paper has changed since it was loaded, the editor stays open with your draft. Copy any text you want to keep before closing the dialog to reload the library.

### Keep a reading journal

Open **Paper Details > Reading Journal** to see your sessions, newest first. Each entry shows its original number, timestamp, and only the questions you answered.

1. Select **+ Add Journal Entry**. The button stays visible as you scroll through earlier sessions.
2. Answer at least one of the six prompts. Use **Tab** and **Shift+Tab** to move between responses and **Enter** to start a new line.
3. Choose **Save Entry** to back up the library and append a timestamped entry. The journal stays open and scrolls to the new entry. **Cancel** or **Esc** asks before discarding a nonempty draft. Discarding leaves your place in the journal unchanged.

If a save fails or the app detects that the paper changed elsewhere, the form stays open with your draft. Copy your responses before closing the form if you need to reload the library.

### Add a paper

1. Click **Add Paper** (the plus icon) in the sidebar. Enter a title and author. The publication year defaults to the current year and the reading status defaults to **To Read**.
2. Optionally enter a DOI, source URL, comma-separated tags, and multiline notes. **Browse** selects a PDF path without copying the file.
3. Click **Save Paper**. The form requires a title and author, cleans up tags and the PDF path, normalizes the DOI, and records today's date.
4. If the DOI or the title and publication year match an existing paper, choose **No** to keep editing or **Yes** to add another copy. **Cancel** or **Esc** asks before discarding form changes.

After a successful save, the table refreshes automatically. The first save creates `papers.json`. Each subsequent save backs up the previous library in `backups/` before replacing it. If the app can't read the JSON or write the file, it shows an error and keeps the form open. See the [design guide](DESIGN.md) for the planned interface.

### GUI development in VS Code

The CLI does not require PySide6. For GUI development, open the project folder in VS Code. With Python 3.14 installed, run these commands in PowerShell from the project root:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-gui.txt
.\.venv\Scripts\python.exe -m pip check
```

If the Python launcher is unavailable, replace `py -3.14` with `& "C:\path\to\python.exe"` using your installed Python path. Run **Python: Select Interpreter** from the Command Palette and select `.venv\Scripts\python.exe`. Open a new terminal after switching interpreters.

After setup, launch the preview from the project root:

```powershell
.\.venv\Scripts\python.exe main.py
```
