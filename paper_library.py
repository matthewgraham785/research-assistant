import json
import os
import shutil
from datetime import datetime
from pypdf import PdfReader

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))

READING_QUESTIONS = [
    ("reading_progress", "What page or section are you on? "),
    ("learned", "What have you learned so far? "),
    ("questions", "What questions have come up? "),
    ("investigate", "What concepts need further investigation? "),
    ("important_passages", "Any important passages or references? "),
    ("next_steps", "Where should you resume reading? ")
]

DISCOVERY_QUESTIONS = [
    ("discovery_interest", "Why are you interested in this paper? "),
    ("discovery_expectations", "What do you hope to learn? "),
    ("discovery_connection", "How might this connect to your research interests? ")
]

DISCOVERY_FIELDS = [
    ("discovery_interest", "Initial Interest"),
    ("discovery_expectations", "Learning Expectations"),
    ("discovery_connection", "Potential Research Connection")
]

REVIEW_QUESTIONS = [
    ("research_problem", "What problem is this paper trying to solve? "),
    ("why_it_matters", "Why does this problem matter? "),
    ("main_finding", "What is the main finding? "),
    ("connection_to_interests", "How does this connect to your interests? "),
    ("future_research", "What future research did the paper mention? "),
    ("questions", "What questions did this paper make you ask? "),
    ("ideas_sparked", "What ideas did this paper spark? "),
    ("one_sentence_takeaway", "What is your one-sentence takeaway? ")
]

RESEARCH_FIELDS = [
    ("research_problem", "Research Problem"),
    ("why_it_matters", "Why It Matters"),
    ("main_finding", "Main Finding"),
    ("connection_to_interests", "Connection to Interests"),
    ("future_research", "Future Research"),
    ("questions", "Questions"),
    ("ideas_sparked", "Ideas Sparked"),
    ("one_sentence_takeaway", "One-Sentence Takeaway")
]

def display_paper_list(papers):
    for index, paper in enumerate(papers):
        print(f"{index + 1}. {paper['title']} by {paper['author']}")

def display_reading_journal(paper):
    journal = paper.get("reading_journal", [])

    if not journal:
        return

    print("Reading Journal")
    print("-" * 30)

    for number, entry in enumerate(journal, start=1):
        timestamp = entry.get("timestamp", "Unknown")
        print(f"Entry {number} - {timestamp.replace('T', ' ')}")

        for field_key, question_text in READING_QUESTIONS:
            answer = entry.get(field_key, "")

            if answer:
                label = field_key.replace("_", " ").title()
                print(f"{label}: {answer}")

        print()

def display_paper(paper):
    status_message = get_status_message(paper['status'])
    notes = paper.get("notes", "")
    tags = get_paper_tags(paper)
    print("Paper Info")
    print(f"Title: {paper['title']}")
    print(f"Author: {paper['author']}")
    print(f"Publication Year: {paper['publication_year']}")
    print(f"Date Added: {paper.get('date_added', 'Unknown')}")
    print(f"DOI: {paper.get('doi') or 'Not provided'}")
    print(f"Source URL: {paper.get('source_url') or 'Not provided'}")
    print(f"Tags: {', '.join(tags)}")
    print(f"Status: {paper['status']} - {status_message}")
    print(f"Reading Message: {status_message}")
    pdf_path = paper.get("pdf_path", "")
    print(f"PDF Path: {pdf_path}")

    if pdf_file_exists(pdf_path):
        print("PDF File: Found")
    else:
        print("PDF File: Not Found")
    print()
    print("Paper Discovery")
    for field_key, field_label in DISCOVERY_FIELDS:
        print(f"{field_label}: {paper.get(field_key, '')}")
    print()
    display_reading_journal(paper)
    print("Research Notes")
    for field_key, field_label in RESEARCH_FIELDS:
        print(f"{field_label}: {paper.get(field_key, '')}")
    print(f"Notes: {notes}")
    print("-" * 30)

def choose_paper(papers, action_description):
    if len(papers) == 0:
        print("Your library is empty.")
        return None

    display_paper_list(papers)

    choice_text = input(f"Enter the number of the paper you want to {action_description}, or press Enter to return to menu: ").strip()

    if choice_text == "":
        return None
    
    if choice_text.isdigit():
        choice = int(choice_text)
        index = choice - 1

        if index >= 0 and index < len(papers):
            return papers[index]
        else:
            print("That paper number does not exist.")
            return None
    else:
        print("Please enter a number.")
        return None

def choose_papers_for_export(papers):
    if not papers:
        print("Your library is empty.")
        return []

    display_paper_list(papers)

    choice_text = input(
        "Enter paper numbers separated by commas, 'all', or press Enter to cancel: "
    ).strip().lower()

    if not choice_text:
        return []

    if choice_text == "all":
        return papers.copy()

    selected_papers = []
    selected_indexes = set()

    for choice in choice_text.split(","):
        choice = choice.strip()

        try:
            index = int(choice) - 1
        except ValueError:
            print("Please enter valid paper numbers.")
            return []

        if index < 0 or index >= len(papers):
            print("That paper number does not exist.")
            return []

        if index not in selected_indexes:
            selected_papers.append(papers[index])
            selected_indexes.add(index)

    return selected_papers    

def confirm_action(message):
    answer = input(message).strip().lower()
    return answer == "yes"

def normalize_doi(doi):
    doi = doi.strip().lower()

    prefixes = (
        "https://doi.org/",
        "http://doi.org/",
        "https://dx.doi.org/",
        "http://dx.doi.org/",
        "doi:"
    )

    for prefix in prefixes:
        if doi.startswith(prefix):
            doi = doi.removeprefix(prefix)
            break

    return doi.strip()

def find_duplicate_doi(papers, doi):
    normalized_doi = normalize_doi(doi)

    if not normalized_doi:
        return None

    for paper in papers:
        existing_doi = normalize_doi(paper.get("doi", ""))

        if existing_doi == normalized_doi:
            return paper

    return None

def find_duplicate_title(papers, title, publication_year):
    normalized_title = title.strip().lower()

    if not normalized_title:
        return None

    for paper in papers:
        existing_title = paper.get("title", "").strip().lower()

        if (
            existing_title == normalized_title
            and paper.get("publication_year") == publication_year
        ):
            return paper

    return None

def find_duplicate_paper(papers, new_paper):
    duplicate = find_duplicate_doi(
        papers,
        new_paper.get("doi", "")
    )

    if duplicate is not None:
        return duplicate, "doi"

    duplicate = find_duplicate_title(
        papers,
        new_paper["title"],
        new_paper["publication_year"]
    )

    if duplicate is not None:
        return duplicate, "title"

    return None, None

def confirm_duplicate_paper(papers, new_paper):
    duplicate, match_type = find_duplicate_paper(papers, new_paper)

    if duplicate is None:
        return True

    if match_type == "doi":
        print("A paper with this DOI already exists.")
    elif match_type == "title":
        print("A paper with the same title and publication year already exists.")

    print(f"Title: {duplicate['title']}")
    print(f"Author: {duplicate['author']}")
    print(f"Publication Year: {duplicate['publication_year']}")
    print(f"DOI: {duplicate.get('doi') or 'Not provided'}")

    return confirm_action("Would you still like to add this paper? (yes/no): ")

def clean_pdf_path(pdf_path):
    return pdf_path.strip().strip('"')      

def pdf_file_exists(pdf_path):
    if pdf_path == "":
        return False

    if not os.path.isabs(pdf_path):
        pdf_path = os.path.join(PROJECT_DIR, pdf_path)

    return os.path.isfile(pdf_path)

def display_library(papers):
    paper = choose_paper(papers, "view")

    if paper is None:
        return

    display_paper(paper)

def get_publication_year(): 
    
    while True:
        year_text = input("Enter publication year: ").strip()
        if year_text.isdigit():
            return int(year_text)
        else:
            print("Please enter a valid year.")

def get_status():
    allowed_statuses = ["read", "reading", "to read"]            
    while True:
        status = input("Enter paper status (read, reading, to read): ").strip().lower()
        if status in allowed_statuses:
            return status
        else:
            print("Please enter: to read, reading, or read.")

def create_paper():
    new_title = input("Enter paper title, or press Enter to cancel: ").strip()
    if not new_title:
        print("Paper creation canceled.")
        return None
    
    new_author = input("Enter paper author: ") 
    new_publication_year = get_publication_year()
    new_tags = get_tags()
    new_status = get_status()
    new_notes = input("Enter notes, or press Enter to skip: ").strip()
    new_pdf_path = input("Enter PDF file path, or press Enter to skip: ")
    new_pdf_path = clean_pdf_path(new_pdf_path)
    new_doi = normalize_doi(input("Enter DOI, or press Enter to skip: "))
    new_source_url = input("Enter source URL, or press Enter to skip: ").strip()
    

    new_paper = {    
        "title": new_title,
        "author": new_author,
        "publication_year": new_publication_year,
        "date_added": datetime.now().date().isoformat(),
        "tags": new_tags,
        "status": new_status,
        "notes": new_notes,
        "pdf_path": new_pdf_path,
        "doi": new_doi,
        "source_url": new_source_url
    }

    return new_paper

def get_status_message(status):
    if status == "read":
        return "You have read this paper."
    elif status == "reading":
        return "You are currently reading this paper."
    else:
        return "You have not read this paper yet."
    
def get_tags():
    tag_text = input("Enter paper tags (comma separated): ").strip()

    if tag_text == "":
        return []
    
    tags = tag_text.split(",")

    cleaned_tags = []

    for tag in tags:
        cleaned_tags.append(tag.strip())

    return cleaned_tags

def get_paper_tags(paper):
    tags = paper.get("tags")

    if tags is None:
        old_tag = paper.get("tag", "")

        if isinstance(old_tag, list):
            tags = old_tag
        else:
            tags = [old_tag]

    return tags

# Storage functions

def format_paper_for_export(paper):
    tags = get_paper_tags(paper)

    lines = [
        f"## {paper['title']}",
        "",
        f"- **Author:** {paper['author']}",
        f"- **Publication Year:** {paper['publication_year']}",
        f"- **Date Added:** {paper.get('date_added', 'Unknown')}",
        f"- **DOI:** {paper.get('doi') or 'Not provided'}",
        f"- **Source URL:** {paper.get('source_url') or 'Not provided'}",
        f"- **Reading Status:** {paper.get('status') or 'Not specified'}",
        f"- **Tags:** {', '.join(tags)}",
        ""
    ]

    lines.append("### Paper Discovery")
    lines.append("")

    for field_key, field_label in DISCOVERY_FIELDS:
        answer = paper.get(field_key, "")

        if answer:
            lines.append(f"- **{field_label}:** {answer}")

    journal = paper.get("reading_journal", [])

    if journal:
        lines.append("")
        lines.append("### Reading Journal")

        for number, entry in enumerate(journal, start=1):
            timestamp = entry.get("timestamp", "Unknown")

            lines.append("")
            lines.append(f"#### Entry {number} - {timestamp.replace('T', ' ')}")
            lines.append("")

            for field_key, question_text in READING_QUESTIONS:
                answer = entry.get(field_key, "")

                if answer:
                    label = field_key.replace("_", " ").title()
                    lines.append(f"- **{label}:** {answer}")

    lines.append("")
    lines.append("### Research Notes")
    lines.append("")

    for field_key, field_label in RESEARCH_FIELDS:
        answer = paper.get(field_key, "")

        if answer:
            lines.append(f"- **{field_label}:** {answer}")

    notes = paper.get("notes", "")

    if notes:
        lines.append(f"- **Personal Notes:** {notes}")

    lines.append("")

    return "\n".join(lines)

def export_for_chatgpt(papers):
    selected_papers = choose_papers_for_export(papers)

    if not selected_papers:
        return

    try:
        export_path = save_chatgpt_export(selected_papers)
    except (OSError, KeyError, TypeError, ValueError) as error:
        print(f"Export failed: {error}")
        return

    print(f"Successfully exported {len(selected_papers)} papers.")
    print(f"Saved to: {export_path}")


def save_chatgpt_export(selected_papers, export_path=None):
    if not selected_papers:
        raise ValueError("Select at least one paper to export.")

    if export_path is None:
        export_dir = os.path.join(PROJECT_DIR, "exports")

        timestamp = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
        filename = f"research-{timestamp}.md"

        export_path = os.path.join(export_dir, filename)

    export_path = os.path.abspath(export_path)
    export_dir = os.path.dirname(export_path)

    if not export_path.lower().endswith(".md"):
        raise ValueError("Exports must be Markdown files.")

    temp_path = export_path + ".tmp"
    temp_created = False

    try:
        os.makedirs(export_dir, exist_ok=True)

        with open(temp_path, "x", encoding="utf-8") as file:
            temp_created = True
            file.write("# Research Workspace Export\n\n")
            file.write(f"Total papers: {len(selected_papers)}\n\n")

            for paper in selected_papers:
                file.write(format_paper_for_export(paper))
                file.write("\n---\n\n")

        os.replace(temp_path, export_path)

    except (OSError, KeyError, TypeError, ValueError):
        if temp_created:
            try:
                os.remove(temp_path)
            except OSError:
                pass

        raise

    return export_path

def backup_library():
    library_path = os.path.join(PROJECT_DIR, "papers.json")

    if not os.path.isfile(library_path):
        return

    backup_dir = os.path.join(PROJECT_DIR, "backups")
    os.makedirs(backup_dir, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    backup_name = f"papers-{timestamp}.json"
    backup_path = os.path.join(backup_dir, backup_name)

    shutil.copy2(library_path, backup_path)

def get_available_backups():
    backup_dir = os.path.join(PROJECT_DIR, "backups")

    if not os.path.isdir(backup_dir):
        return []

    backups = []

    for filename in os.listdir(backup_dir):
        if filename.startswith("papers-") and filename.endswith(".json"):
            backup_path = os.path.join(backup_dir, filename)

            if os.path.isfile(backup_path):
                backups.append(filename)

    backups.sort(reverse=True)

    return backups

def choose_backup():
    backups = get_available_backups()

    if not backups:
        print("No backups available.")
        return None

    print("Available Backups:")

    for index, filename in enumerate(backups, start=1):
        print(f"{index}. {filename}")

    choice = input("Select a backup, or press Enter to cancel: ").strip()

    if not choice:
        return None

    try:
        index = int(choice) - 1
    except ValueError:
        print("Please enter a valid number.")
        return None

    if 0 <= index < len(backups):
        return backups[index]

    print("Invalid backup number.")
    return None

def validate_optional_fields(paper):
    text_fields = [
        "notes",
        "pdf_path",
        "extracted_text",
        "date_added",
        "doi",
        "source_url"
    ]

    for field_key, field_label in DISCOVERY_FIELDS + RESEARCH_FIELDS:
        text_fields.append(field_key)

    for field in text_fields:
        if field in paper and not isinstance(paper[field], str):
            return False

    return True

def validate_reading_journal(paper):
    journal = paper.get("reading_journal", [])

    if not isinstance(journal, list):
        return False

    for entry in journal:
        if not isinstance(entry, dict):
            return False

        if not isinstance(entry.get("timestamp"), str):
            return False

        for field_key, question_text in READING_QUESTIONS:
            if field_key in entry and not isinstance(entry[field_key], str):
                return False

    return True

def validate_tags(paper):
    for field in ("tags", "tag"):
        if field not in paper:
            continue

        tags = paper[field]

        if field == "tag" and isinstance(tags, str):
            continue

        if not isinstance(tags, list):
            return False

        for tag in tags:
            if not isinstance(tag, str):
                return False

    return True

def validate_backup(papers):
    if not isinstance(papers, list):
        return False

    for paper in papers:
        if not isinstance(paper, dict):
            return False

        if not isinstance(paper.get("title"), str):
            return False

        if not isinstance(paper.get("author"), str):
            return False

        if type(paper.get("publication_year")) is not int:
            return False

        if paper.get("status") not in ["read", "reading", "to read"]:
            return False

        if not validate_optional_fields(paper):
            return False

        if not validate_reading_journal(paper):
            return False

        if not validate_tags(paper):
            return False

    return True

def restore_backup(papers):
    filename = choose_backup()

    if filename is None:
        return

    backup_path = os.path.join(PROJECT_DIR, "backups", filename)

    try:
        with open(backup_path, "r") as file:
            restored_papers = json.load(file)
    except (OSError, ValueError):
        print("Unable to read the backup file.")
        return

    if not validate_backup(restored_papers):
        print("Invalid backup. Your library was not changed.")
        return

    print(f"Selected backup: {filename}")
    print(f"Papers in backup: {len(restored_papers)}")

    if not confirm_action("Replace your current library with this backup? (yes/no): "):
        print("Restoration canceled.")
        return

    try:
        save_papers(restored_papers)
    except (OSError, ValueError):
        print("Restoration failed. Your library was not changed.")
        return

    papers[:] = restored_papers
    print("Library restored successfully!")

def save_papers(papers):
    library_path = os.path.join(PROJECT_DIR, "papers.json")
    temp_path = os.path.join(PROJECT_DIR, "papers.json.tmp")

    with open(temp_path, "w") as file:
        json.dump(papers, file, indent=4)

    backup_library()
    os.replace(temp_path, library_path) 

def load_papers():
    try:
        with open(os.path.join(PROJECT_DIR, 'papers.json'), 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []  
    
def migrate_paper_tags(papers):
    changes_made = False

    for paper in papers:
        if "tags" not in paper:
            old_tag = paper.get("tag", "")

            if isinstance(old_tag, list):
                paper["tags"] = old_tag
            elif old_tag == "":
                paper["tags"] = []
            else:
                paper["tags"] = [old_tag]

            changes_made = True

        if "tag" in paper:
            del paper["tag"]
            changes_made = True

    if changes_made:
        save_papers(papers)

def find_search_matches(paper, search_text):
    matches = []

    search_fields = {
        "Title": paper.get("title", ""),
        "Author": paper.get("author", ""),
        "Tags": ", ".join(get_paper_tags(paper)),
        "Personal Notes": paper.get("notes", ""),
        "PDF Text": paper.get("extracted_text", ""),
        "DOI": paper.get("doi", ""),
        "Source URL": paper.get("source_url", "")
    }

    search_text = search_text.strip().lower()

    if not search_text:
        return []

    for label, value in search_fields.items():
        if search_text in value.lower():
            matches.append(label)

    for field_key, field_label in DISCOVERY_FIELDS + RESEARCH_FIELDS:
        answer = paper.get(field_key, "")

        if search_text in answer.lower():
            matches.append(field_label)

    journal = paper.get("reading_journal", [])

    for number, entry in enumerate(journal, start=1):
        for field_key, question_text in READING_QUESTIONS:
            answer = entry.get(field_key, "")

            if search_text in answer.lower():
                label = field_key.replace("_", " ").title()
                matches.append(f"Journal Entry {number}: {label}")            

    return matches           

def search_papers(papers):
    search_text = input("Search papers: ").strip()

    if not search_text:
        print("Search canceled.")
        return

    found_papers = []

    for paper in papers:
        matches = find_search_matches(paper, search_text)

        if matches:
            found_papers.append((paper, matches))

    if not found_papers:
        print("No papers found matching your search.")
        return

    print(f"\nFound {len(found_papers)} matching papers:\n")

    for number, (paper, matches) in enumerate(found_papers, start=1):
        print(f"{number}. {paper['title']} ({paper['publication_year']})")
        print(f"   Author: {paper['author']}")
        print(f"   Matched in: {', '.join(matches)}")
        print()

    while True:
        choice_text = input(
            "Enter a paper number to view details, or press Enter to cancel: "
        ).strip()

        if not choice_text:
            return

        try:
            index = int(choice_text) - 1
        except ValueError:
            print("Please enter a valid number.")
            continue

        if 0 <= index < len(found_papers):
            paper, matches = found_papers[index]
            display_paper(paper)
            return

        print("That paper number does not exist.")

def delete_paper(papers):
    paper = choose_paper(papers, "delete")

    if paper is None:
        return

    if not confirm_action(f"Are you sure you want to delete '{paper['title']}'? (yes/no): "):
        print("Delete canceled.")
        return

    papers.remove(paper)
    save_papers(papers)
    print("Paper deleted successfully!")

def edit_paper(papers):
    paper = choose_paper(papers, "edit")

    if paper is None:
        return

    print(f"Editing: {paper['title']}")
    print("What would you like to edit? ")
    editable_fields = {
        "1": ("title", "Title"),
        "2": ("author", "Author"),
        "3": ("publication_year", "Publication Year"),
        "4": ("tags", "Tags"),
        "5": ("status", "Status"),
        "6": ("notes", "Notes"),
        "7": ("pdf_path", "PDF Path"),
        "8": ("doi", "DOI"),
        "9": ("source_url", "Source URL")
    }

    next_choice_number = len(editable_fields) + 1

    for field_key, field_label in DISCOVERY_FIELDS + RESEARCH_FIELDS:
        editable_fields[str(next_choice_number)] = (field_key, field_label)
        next_choice_number = next_choice_number + 1

    for choice_number, field_info in editable_fields.items():
        field_key, field_label = field_info
        print(f"{choice_number}. {field_label}")

    field_choice = input("Choose a field: ").strip()

    if field_choice in editable_fields:
        field_key, field_label = editable_fields[field_choice]

        if field_key == "publication_year":
            new_value = get_publication_year()
        elif field_key == "tags":
            new_value = get_tags()
        elif field_key == "status":
            new_value = get_status()
        elif field_key == "pdf_path":
            new_value = clean_pdf_path(input("Enter new PDF path: "))
        elif field_key == "doi":
            new_value = normalize_doi(input("Enter new DOI: "))    
        else:
            new_value = input(f"Enter new {field_label}: ").strip()
        if field_key == "pdf_path" and new_value != paper.get("pdf_path", ""):
            paper.pop("extracted_text", None)


        paper[field_key] = new_value
    else:
        print("Invalid choice. No changes made.")
        return

    save_papers(papers)
    print("Paper updated successfully!")
            
def show_menu():
    print("Research Library Menu")
    print("1. Add paper")
    print("2. View library")
    print("3. Search papers")
    print("4. Delete paper")
    print("5. Edit paper")
    print("6. Filter by status")
    print("7. Filter by tag")
    print("8. List all tags")
    print("9. Reading dashboard")
    print("10. Filter by year")
    print("11. Review paper")
    print("12. List missing PDFs")
    print("13. Open PDF")
    print("14. Preview PDF text")
    print("15. Restore backup")
    print("16. Export for ChatGPT")
    print("17. Exit") 

def pause_before_menu():
    input("Press Enter to return to the menu...")         

def filter_by_status(papers):
    if len(papers) == 0:
        print("Your library is empty.")
        return
    
    status = get_status()

    matching_papers = []

    for paper in papers:
        if paper['status'] == status:
            matching_papers.append(paper)

    if len(matching_papers) == 0:
        print("No papers found with that status.")
    else:
        display_paper_list(matching_papers)

def filter_by_tag(papers):
    if len(papers) == 0:
        print("Your library is empty.")
        return
    
    tag_search = input("Enter tag to filter by: ").strip().lower()

    matching_papers = []

    for paper in papers:
        tags = get_paper_tags(paper)

        for tag in tags:
            if tag_search == tag.lower():
                matching_papers.append(paper)
        
    if len(matching_papers) == 0:
        print("No papers found with that tag.")
    else:
        display_paper_list(matching_papers)

def filter_by_year(papers):
    if len(papers) == 0:
        print("Your library is empty.")
        return
    year = get_publication_year()

    matching_papers = []

    for paper in papers:
        if paper['publication_year'] == year:
            matching_papers.append(paper)

    if len(matching_papers) == 0:
        print("No papers found from that year.")
    else:
        display_paper_list(matching_papers)

def list_all_tags(papers):
    all_tags = set()

    for paper in papers:
        tags = get_paper_tags(paper)

        for tag in tags:
            if tag !="":
                all_tags.add(tag)

    if len(all_tags) == 0:
        print("No tags found.")
    else:
        print("Tags in your library:")
        for tag in sorted(all_tags):
            print(f"- {tag}")

def get_latest_journal_entry(paper):
    journal = paper.get("reading_journal", [])

    if not journal:
        return None

    return journal[-1]

def get_currently_reading(papers):
    currently_reading = []

    for paper in papers:
        if paper.get("status") == "reading":
            latest_entry = get_latest_journal_entry(paper)

            currently_reading.append((paper, latest_entry))

    return currently_reading

def get_recently_added(papers, limit=5):
    dated_papers = []

    for paper in reversed(papers):
        if paper.get("date_added"):
            dated_papers.append(paper)

    sorted_papers = sorted(
        dated_papers,
        key=lambda paper: paper["date_added"],
        reverse=True
    )

    return sorted_papers[:limit]

def get_library_stats(papers):
    stats = {
        "total": len(papers),
        "to read": 0,
        "reading": 0,
        "read": 0
    }

    for paper in papers:
        status = paper["status"]

        if status in ("to read", "reading", "read"):
            stats[status] += 1

    return stats

def show_library_stats(papers):
    stats = get_library_stats(papers)

    print("Library Statistics:")
    print(f"Total papers: {stats['total']}")
    print(f"To read: {stats['to read']}")
    print(f"Reading: {stats['reading']}")
    print(f"Read: {stats['read']}")

def show_reading_dashboard(papers):
    print("=" * 50)
    print("RESEARCH DASHBOARD".center(50))
    print("=" * 50)
    print()

    show_library_stats(papers)

    currently_reading = get_currently_reading(papers)
    recently_added = get_recently_added(papers)
    dashboard_papers = []

    print()
    print("-" * 50)
    print("CURRENTLY READING")
    print("-" * 50)

    if not currently_reading:
        print("No papers currently being read.")

    for paper, entry in currently_reading:
        dashboard_papers.append(paper)
        number = len(dashboard_papers)
        print()
        print(f"{number}. {paper['title']}")
        print(f"   Author: {paper['author']}")

        if entry is not None:
            timestamp = entry.get("timestamp", "Unknown")
            progress = entry.get("reading_progress") or "Not recorded"
            next_steps = entry.get("next_steps") or "Not recorded"

            print(f"   Last Session: {timestamp[:10]}")
            print(f"   Progress: {progress}")
            print(f"   Next Steps: {next_steps}")
        else:
            print("   Last Session: No journal entries")

    print()
    print("-" * 50)
    print("RECENTLY ADDED")
    print("-" * 50)

    if not recently_added:
        print("No recently added papers.")

    for paper in recently_added:
        dashboard_papers.append(paper)
        number = len(dashboard_papers)
        print()
        print(f"{number}. {paper['title']}")
        print(f"   Added: {paper['date_added']}")

    print()
    print("=" * 50)

    if not dashboard_papers:
        return

    while True:
        choice_text = input(
            "Enter a paper number to view details, or press Enter to return to the menu: "
        ).strip()

        if not choice_text:
            return

        try:
            index = int(choice_text) - 1
        except ValueError:
            print("Please enter a valid number.")
            continue

        if 0 <= index < len(dashboard_papers):
            display_paper(dashboard_papers[index])
            return

        print("That paper number does not exist.")

def ask_review_question(paper, field_key, question_text):
    current_answer = paper.get(field_key, "")

    if current_answer != "":
        print(f"Current answer: {current_answer}")

    answer = input(question_text).strip()

    if answer != "":
        paper[field_key] = answer

def extract_pdf_text(pdf_path):
    full_path = os.path.join(PROJECT_DIR, pdf_path)
    reader = PdfReader(full_path)

    extracted_text = ""

    for page in reader.pages:
        extracted_text += (page.extract_text() or "") + "\n"

    return extracted_text.strip() 

def preview_pdf_text(papers):
    paper = choose_paper(papers, "preview text from")

    if paper is None:
        return

    pdf_path = paper.get("pdf_path", "")

    if not pdf_file_exists(pdf_path):
        print("PDF file not found.")
        return

    try:
        text = extract_pdf_text(pdf_path)

        if not text:
            print("No extractable text found.")
            return

        print(f"Text Preview: {paper['title']}")
        print(text[:1000])

        if confirm_action("Would you like to save the extracted text? (yes/no): "):
            paper["extracted_text"] = text
            save_papers(papers)
            print("Extracted text saved successfully!")
        else:
            print("Extracted text was not saved.")

    except Exception as error:
        print(f"Unable to extract PDF text: {error}")       

def open_pdf(papers):
    paper = choose_paper(papers, "open a PDF for")

    if paper is None:
        return

    pdf_path = paper.get("pdf_path", "")

    if not pdf_path:
        print("No PDF is attached to this paper.")
        return

    if not pdf_path.lower().endswith(".pdf"):
        print("The selected file must be a PDF.")
        return

    if not pdf_file_exists(pdf_path):
        print("PDF file not found.")
        return

    full_path = os.path.join(PROJECT_DIR, pdf_path)

    try:
        os.startfile(full_path)
        print("Opening PDF...")
    except OSError as error:
        print(f"Unable to open PDF: {error}")        

def list_missing_pdfs(papers):
    if len(papers) == 0:
        print("Your library is empty.")
        return

    missing_pdfs = []

    for paper in papers:
        pdf_path = paper.get("pdf_path", "")

        if not pdf_file_exists(pdf_path):
            missing_pdfs.append(paper)

    if len(missing_pdfs) == 0:
        print("All papers have valid PDF paths.")
    else:
        print("Papers with missing PDF files:")
        display_paper_list(missing_pdfs)

def add_reading_entry(paper):
    print("Active Reading Journal")
    print("Press Enter to skip any question.")

    entry = {}

    for field_key, question_text in READING_QUESTIONS:
        answer = input(question_text).strip()

        if answer != "":
            entry[field_key] = answer

    if not entry:
        print("No entry added.")
        return False

    entry["timestamp"] = datetime.now().isoformat(timespec="seconds")

    if "reading_journal" not in paper:
        paper["reading_journal"] = []

    paper["reading_journal"].append(entry)
    return True

def review_paper(papers):
    paper = choose_paper(papers, "review")
    if paper is None:
        return
        
    print(f"Reviewing: {paper['title']}")

    if paper["status"] == "to read":
        questions = DISCOVERY_QUESTIONS
        print("Paper Discovery")

    elif paper["status"] == "reading":
        if add_reading_entry(paper):
            save_papers(papers)
            print("Reading journal entry saved.")
        return

    else:
        questions = REVIEW_QUESTIONS
        print("Research Review")

    print("Press Enter to keep the current answer.")
    total_questions = len(questions)

    for question_number, (field_key, question_text) in enumerate(questions, start=1):
        print(f"Question {question_number} of {total_questions}:")
        ask_review_question(paper, field_key, question_text)
    save_papers(papers)
    print("Review complete. Answers saved.")
        
if __name__ == "__main__":
    papers = load_papers()
    migrate_paper_tags(papers)

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            new_paper = create_paper()

            if new_paper is not None:
                if confirm_duplicate_paper(papers, new_paper):
                    papers.append(new_paper)
                    save_papers(papers)
                    print("Paper added successfully!")
                else:
                    print("Paper addition canceled.")

            pause_before_menu()
        elif choice == "2":
            display_library(papers)
            pause_before_menu()
        elif choice == "3":
            search_papers(papers)
            pause_before_menu()
        elif choice == "4":
            delete_paper(papers)
        elif choice == "5":
            edit_paper(papers)
        elif choice == "6":
            filter_by_status(papers)
            pause_before_menu()
        elif choice == "7":
            filter_by_tag(papers)
            pause_before_menu()
        elif choice == "8":
            list_all_tags(papers)
            pause_before_menu()
        elif choice == "9":
            show_reading_dashboard(papers)
            pause_before_menu()
        elif choice == "10":
            filter_by_year(papers)
            pause_before_menu()
        elif choice == "11":
            review_paper(papers)
            pause_before_menu()
        elif choice == "12":
            list_missing_pdfs(papers)
            pause_before_menu()
        elif choice == "13":
            open_pdf(papers)
            pause_before_menu()
        elif choice == "14":
            preview_pdf_text(papers)
            pause_before_menu()
        elif choice == "15":
            restore_backup(papers)
            pause_before_menu()
        elif choice == "16":
            export_for_chatgpt(papers)
            pause_before_menu()
        elif choice == "17":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")
    

