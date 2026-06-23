# Research Assistant

A beginner-friendly Python project for building a research library manager for academic papers.

## Project Goal

This project is part of my journey learning Python and preparing for graduate study in Human-Centered Artificial Intelligence.

The long-term goal is to build a research assistant that can help organize, search, summarize, and eventually analyze academic papers.

## Current Features

- Add papers with title, author, publication year, tags, reading status, and notes
- Save papers to a JSON file
- Load saved papers when the program starts
- View the full paper library
- View details for one paper
- Search papers by title, author, tags, or notes
- Edit existing papers
- Delete papers
- Filter papers by reading status
- Filter papers by exact tag
- Filter papers by publication year
- List all tags in the library
- Show basic library stats
- Validate publication year and reading status input
- Support multiple tags per paper
- Migrate older single-tag paper data to the newer multiple-tags format

## How To Run

```bash
python paper_library.py
```

The app stores its saved paper library in:

```text
papers.json
```

## Data Shape

Each saved paper uses a structure like this:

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
- Comparing saved paper data to user input
- Refactoring with helper functions
- Data migration
- Git and GitHub version control

## Roadmap

- Organize the code into clearer sections
- Add a date-added field
- Store file paths for paper PDFs
- Check whether saved PDF paths exist
- Extract text from PDFs
- Add AI-generated paper summaries
- Add study question generation
- Add semantic search across papers
- Build a graphical or web-based interface
