# Research Assistant Handoff

This document is a continuation note for the Python research assistant project. Use it when moving to another computer, another editor, or a new Codex session.

## Project Goal

Matthew is learning Python from the beginning by building a command-line research assistant for academic papers.

The project started as a paper library manager. That is still the right beginner-friendly foundation, but the long-term vision is broader now: build the research tool Matthew personally wishes existed.

The application should become a research workspace and notebook, not only a place to store bibliographic information.

## Long-Term Vision

The long-term goal is to grow this into a human-centered AI research tool that helps Matthew become a better researcher.

Important design principle:

- The software should encourage Matthew to think first and let AI assist second.
- AI should help organize, compare, and deepen Matthew's own thinking.
- The project should not become a tool that simply summarizes papers so the user does not have to think.

## Development Phases

### Phase 1: Research Workspace

The current app should grow from a paper library into a research notebook.

Each paper should eventually store Matthew's own analysis, including:

- Research problem
- Why it matters
- Main finding
- Connection to Matthew's interests
- Future research
- Questions it made Matthew ask
- Ideas it sparked
- One sentence takeaway

This phase should come before PDF extraction or AI features. The next major design direction is to help Matthew write and organize his own thoughts about each paper.

### Phase 2: PDF Integration

After the research notebook functionality is working, add support for attaching PDFs to papers.

Future PDF features may include:

- Store PDF paths
- Verify files exist
- Extract text
- Associate extracted text with each paper

### Phase 3: AI Research Assistant

Only after the research workspace and PDF integration phases are working, explore AI features that support Matthew's thinking.

Possible future AI features:

- Paper summaries
- Study question generation
- Finding recurring themes across papers
- Comparing papers
- Semantic search
- Identifying recurring research questions in Matthew's notes

## Teaching Approach

Keep the teaching style step-by-step and beginner-friendly.

- Explain the user goal in plain language.
- Break the goal into small steps.
- Map each step to a Python pattern.
- Let Matthew implement small pieces where possible.
- Run the program and inspect errors together.
- Explain the concept that was practiced.
- Commit meaningful milestones to Git/GitHub.

Do not simply generate the full project. The learning process matters as much as the finished code.

## Current App

The main app is a command-line Python program:

```text
paper_library.py
```

It stores paper data in:

```text
papers.json
```

The project is connected to GitHub as a private repository.

## Current Features

- Add papers
- View a short paper list
- View details for one paper
- Search by title, author, tags, or notes
- Delete papers
- Edit papers
- Save and load papers with JSON
- Validate publication year input
- Validate reading status input
- Add notes to papers
- Support multiple tags per paper
- Migrate old `tag` fields into new `tags` lists
- Filter by reading status
- Filter by exact tag
- Filter by publication year
- List all tags
- Show library stats
- Use Git/GitHub commits as project checkpoints
- Maintain project documentation in `README.md`

## Current Menu

The app menu is currently expected to be close to:

```text
1. Add paper
2. View library
3. Search papers
4. Delete paper
5. Edit paper
6. Filter by status
7. Filter by tag
8. List all tags
9. Library stats
10. Filter by year
11. Exit
```

## Most Recent Feature

The most recent completed feature is:

```text
Filter by publication year
```

What changed in the app:

- Added a function named `filter_by_year(papers)`.
- Checked whether the library is empty before filtering.
- Asked for a year using `get_publication_year()`.
- Created an empty list named `matching_papers`.
- Looped through the papers.
- Checked whether each paper's `publication_year` matches the requested year.
- Added matching papers to `matching_papers`.
- Displayed matches with `display_paper_list(matching_papers)`.
- Added menu option `10. Filter by year`.
- Moved exit to menu option `11. Exit`.
- Routed choice `"10"` to `filter_by_year(papers)` in the main loop.

The key comparison was:

```python
if paper["publication_year"] == year:
```

This asks Python whether the paper's saved year is the same as the year the user typed.

## Current Data Shape

Each paper should look roughly like this:

```json
{
  "title": "Example Paper",
  "author": "Author Name",
  "publication_year": 2026,
  "tags": ["hci", "ai", "research"],
  "status": "reading",
  "notes": "My notes about the paper"
}
```

Older saved data used a single string field:

```json
{
  "tag": "single tag"
}
```

That older shape has been migrated to:

```json
{
  "tags": ["single tag"]
}
```

Keep compatibility with older saved paper data in mind when changing data-related code.

## Helper Functions Worth Preserving

These helper functions were introduced to reduce repeated code and make the program easier to read:

- `get_paper_tags(paper)`
- `display_paper_list(papers)`
- `get_publication_year()`
- `get_status()`
- `show_menu()`

When adding new features, prefer small helper functions over repeating the same logic in several places.

## Concepts Learned So Far

- Variables
- Strings and numbers
- `print()`
- f-strings
- Dictionaries
- Lists
- Lists of dictionaries
- `for` loops
- `while` loops
- Indentation
- Functions
- Parameters
- `return`
- `if`, `elif`, and `else`
- The difference between `=` and `==`
- Comparing dictionary values with user input
- User input with `input()`
- String methods like `.strip()` and `.lower()`
- Validation with `.isdigit()`
- Checking membership with `in`
- JSON storage with `json.dump()` and `json.load()`
- Error reading and debugging
- Helper functions
- Refactoring
- Sets with `set()`
- Data migration
- Compatibility with old saved data
- Git staging, commits, pushing, and README documentation

## Important Recent Lessons

The library stats function originally used `==` instead of `=` when increasing counters:

```python
read_count == read_count + 1
```

That checks equality. It does not update the value.

The correct version is:

```python
read_count = read_count + 1
```

Continue reinforcing this distinction:

- `=` means assignment.
- `==` means comparison.
- Increment shortcuts like `+= 1` should be introduced later, after the basic assignment pattern feels solid.

The year filter reinforced the same idea from the comparison side:

```python
if paper["publication_year"] == year:
```

Here, `==` is correct because Python is checking whether two values are the same. It is not changing either value.

## Suggested Next Lessons

Good next steps:

- Start Phase 1 by adding one research-analysis field, such as `research_problem`.
- Practice updating the paper data shape one small field at a time.
- Do a short code organization pass when the menu or edit function starts feeling too crowded.
- Add a `date_added` field later.
- Add paper file paths for future PDF support.

Later PDF-related work:

- Store a PDF path.
- Check whether the file exists.
- Extract text from PDFs.

Eventually introduce AI features:

- Summarize notes.
- Summarize PDF text.
- Generate study questions.
- Add semantic search.

## Recent Useful Commit Messages

- `Add library stats`
- `List all paper tags`
- `Add tag filter`
- `Search paper notes`
- `Migrate paper tags data`
- `Support multiple paper tags`
- `Add year filter`
