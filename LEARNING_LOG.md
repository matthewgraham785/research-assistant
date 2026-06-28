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
- Organize paper details into paper info and research notes sections
- Search by title, author, tags, notes, or research-analysis fields
- Delete papers
- Edit papers
- Edit fields through a refactored `editable_fields` menu
- Save and load papers with JSON
- Validate publication year input
- Validate reading status input
- Add notes to papers
- Add research problem analysis to papers
- Add main finding analysis to papers
- Add connection-to-interests analysis to papers
- Add future research analysis to papers
- Add questions field to papers
- Add ideas sparked field to papers
- Add one sentence takeaway to papers
- Add why-it-matters analysis to papers
- Cancel adding a paper by pressing Enter at the title prompt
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
Start Phase 1 research notebook fields
```

What changed in the app:

- Added a `research_problem` field to each new paper.
- Added a `main_finding` field to each new paper.
- Added a `connection_to_interests` field to each new paper.
- Added a `future_research` field to each new paper.
- Added a `questions` field to each new paper.
- Added an `ideas_sparked` field to each new paper.
- Added a `one_sentence_takeaway` field to each new paper.
- Added a `why_it_matters` field to each new paper.
- Displayed these fields when viewing paper details.
- Used `.get()` when displaying these fields so older saved papers do not crash the app.
- Added these fields to the edit menu so they can be updated after a paper is created.
- Practiced the full new-field pattern: ask, store, display, edit.

The key dictionary pattern was:

```python
"research_problem": new_research_problem
```

and:

```python
"main_finding": new_main_finding
```

and:

```python
"connection_to_interests": new_connection_to_interests
```

and:

```python
"future_research": new_future_research
```

and:

```python
"questions": new_questions
```

and:

```python
"ideas_sparked": new_ideas_sparked
```

and:

```python
"one_sentence_takeaway": new_one_sentence_takeaway
```

and:

```python
"why_it_matters": new_why_it_matters
```

Those lines add new labeled pieces of information to each paper dictionary.

## Current Data Shape

Each paper should look roughly like this:

```json
{
  "title": "Example Paper",
  "author": "Author Name",
  "publication_year": 2026,
  "tags": ["hci", "ai", "research"],
  "status": "reading",
  "notes": "My notes about the paper",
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
- `break`
- Indentation
- Functions
- Parameters
- `return`
- `None`
- `if`, `elif`, and `else`
- The difference between `=` and `==`
- Comparing dictionary values with user input
- Adding new fields to dictionaries
- Reading optional dictionary fields with `.get()`
- Updating dictionary values through an edit menu
- Grouping searchable values in a list
- Canceling a function early with `return None`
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

The first Phase 1 research notebook fields reinforced a reusable app-building pattern:

- Ask the user for a value with `input()`.
- Save that value in a variable.
- Store that variable inside the `new_paper` dictionary.
- Display the value later with `paper.get(...)`.
- Let the user update the value in `edit_paper(...)`.

The `why_it_matters` field is especially connected to the project vision because it asks Matthew to explain the importance of a paper in his own words.

The `main_finding` field pairs with `research_problem`:

- `research_problem` asks what question or problem the paper addresses.
- `main_finding` asks what answer, result, or conclusion the paper offers.

The paper detail display was also lightly refactored:

- Paper metadata is grouped under a `Paper Info` heading.
- Research analysis fields are grouped under a `Research Notes` heading.
- This was a refactor, not a new feature: the app shows the same saved data, but in a clearer order.
- A Pylance indentation error happened because one `print()` line had fewer spaces than the rest of the function block.
- The fix reinforced that Python uses indentation to understand which lines belong inside a function.

Search was expanded so it can find text in the new research notebook fields:

- `research_problem`
- `main_finding`
- `connection_to_interests`
- `future_research`
- `questions`
- `ideas_sparked`
- `why_it_matters`
- `one_sentence_takeaway`

This changed search from mostly bibliographic search into research-thinking search. The useful pattern was reading optional fields with `.get(..., "")`, converting them to lowercase, and checking whether the user's search text appears inside them.

The long search condition was then refactored into a `search_fields` list:

```python
search_fields = [
    title,
    author,
    tag_text,
    notes,
    research_problem,
    main_finding,
    why_it_matters,
    one_sentence_takeaway
]
```

The app now loops through that list and uses `break` after finding the first match, so the same paper is not added more than once. This made the search code easier to read and easier to extend later.

The `questions` and `ideas_sparked` fields strengthen the research notebook direction because they capture Matthew's own curiosity and project ideas, not only what the paper says.

The `connection_to_interests` field makes the research notebook more personal:

- `why_it_matters` asks why the paper matters generally.
- `connection_to_interests` asks why the paper matters to Matthew's own academic direction.

A small search bug happened when a comma was accidentally left after `.lower()`:

```python
questions = paper.get("questions", "").lower(),
```

That comma changes the value from a string into a tuple. The fix was to remove the comma so `questions` stays searchable as normal text.

The planned Phase 1 research notebook fields are now complete:

- `research_problem`
- `why_it_matters`
- `main_finding`
- `connection_to_interests`
- `future_research`
- `questions`
- `ideas_sparked`
- `one_sentence_takeaway`

The edit menu was refactored with an `editable_fields` dictionary. Each menu choice maps to a tuple containing the saved dictionary key and the display label. This replaced many repeated `print()` lines and a long `if`/`elif` editing chain.

Important patterns from that refactor:

- Dictionaries can store menu choices.
- Tuples can group related values, such as `("title", "Title")`.
- `field_choice in editable_fields` checks whether a choice exists.
- `papers[index][field_key] = new_value` uses a variable as a dictionary key.
- Special fields like publication year, tags, and status still use helper functions.

The add-paper workflow now supports cancellation:

- At the title prompt, pressing Enter cancels adding a paper.
- `create_paper()` returns `None` when the user cancels.
- The main loop checks `if new_paper is not None:` before appending and saving.
- This prevents accidental blank papers from being saved.

This introduced `None`, which means no value or nothing returned.

## Suggested Next Lessons

Good next steps:

- Do a short cleanup pass on display order, prompts, and search field ordering.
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
- `Add research notebook fields`
