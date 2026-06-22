Research Assistant Continuation Notes
This file is a handoff note for continuing the Python research assistant project on another computer or in another Codex/VS Code session.
Project Goal
Matthew is learning Python from the beginning by building a research assistant and research library manager for academic papers. The long-term goal is to grow this into a human-centered AI research tool that can organize, search, summarize, and eventually analyze academic papers.
The teaching style should remain step-by-step. Do not simply generate the full project. Explain concepts, have Matthew implement small pieces, debug with him, and pause for understanding.
Current App
The main app is a command-line Python program named:
paper_library.py
It stores paper data in:
papers.json
The project is also connected to GitHub as a private repository.
Features Built So Far
Add papers
View a short paper list
View details for one paper
Search by title, author, tags, or notes
Delete papers
Edit papers
Save/load papers with JSON
Validate publication year input
Validate reading status input
Add notes to papers
Support multiple tags per paper
Migrate old tag fields into new tags lists
Filter by status
Filter by exact tag
List all tags
Show library stats
Use Git/GitHub commits as project checkpoints
Maintain a README.md
Concepts Learned
Variables
Strings and numbers
print()
f-strings
Dictionaries
Lists
Lists of dictionaries
Loops with for
Loops with while
Indentation
Functions
Parameters
return
if, elif, and else
Difference between = and ==
User input with input()
String methods like .strip() and .lower()
Validation with .isdigit()
Checking membership with in
JSON storage with json.dump() and json.load()
Error reading/debugging
Helper functions
Refactoring
Sets with set()
Data migration
Compatibility with old saved data
Git staging, commits, pushing, and README documentation
Important Recent Bug Fix
The library stats function originally used == instead of = when increasing counters:
read_count == read_count + 1
That only checks equality. It does not update the value.
The correct version is:
read_count = read_count + 1
This distinction should continue to be reinforced:
=? no, not yet
= later shortcut
= means increment
= should be taught later

= is assignment
== is comparison
Current Likely Menu
The app menu is around:
1. Add paper
2. View library
3. Search papers
4. Delete paper
5. Edit paper
6. Filter by status
7. Filter by tag
8. List all tags
9. Library stats
10. Exit
Current Data Shape
Each paper should now look roughly like:
{
    "title": "Example Paper",
    "author": "Author Name",
    "publication_year": 2026,
    "tags": ["hci", "ai", "research"],
    "status": "reading",
    "notes": "My notes about the paper"
}
Old data used:
"tag": "single tag"
That was migrated to:
"tags": ["single tag"]
Helper Functions Worth Keeping
The project introduced helper functions like:
get_paper_tags(paper)
display_paper_list(papers)
get_publication_year()
get_status()
show_menu()
These are important because they reduce repeated logic and make the code easier to read.
Suggested Next Lessons
Good next steps:
Update README.md to include newer features: notes, multiple tags, filters, stats.
Do a short code organization pass.
Add a "search by year" or "filter by year" feature.
Add a "date added" field.
Add paper file paths for future PDF support.
Begin PDF-related work later:store a PDF path
check whether the file exists
later extract text

Eventually introduce AI features:summarize notes
summarize PDF text
generate study questions
semantic search

Teaching Reminder
Keep using this rhythm:
Explain the user goal
Break it into plain-English steps
Map steps to Python patterns
Have Matthew implement a small piece
Run and inspect errors
Explain the pattern learned
Commit and push meaningful milestones
Good recent commit messages included:
Add library stats
List all paper tags
Add tag filter
Search paper notes
Migrate paper tags data
Support multiple paper tags