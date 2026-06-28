import json

def display_paper_list(papers):
    for index, paper in enumerate(papers):
        print(f"{index + 1}. {paper['title']} by {paper['author']}")

def display_paper(paper):
    status_message = get_status_message(paper['status'])
    notes = paper.get("notes", "")
    tags = get_paper_tags(paper)
    research_problem = paper.get("research_problem", "")
    print("Paper Info")
    print(f"Title: {paper['title']}")
    print(f"Author: {paper['author']}")
    print(f"Publication Year: {paper['publication_year']}")
    print(f"Tags: {', '.join(tags)}")
    print(f"Status: {paper['status']} - {status_message}")  
    print(f"Reading Message: {status_message}")
    print()
    print("Research Notes")
    print(f"Research Problem: {research_problem}")
    print(f"Main Finding: {paper.get('main_finding', '')}")
    print(f"Why It Matters: {paper.get('why_it_matters', '')}")
    print(f"One-Sentence Takeaway: {paper.get('one_sentence_takeaway', '')}")
    print(f"Notes: {notes}")
    print(f"Questions: {paper.get('questions', '')}")
    print(f"Ideas Sparked: {paper.get('ideas_sparked', '')}")
    print(f"Connection to Interests: {paper.get('connectin_to_interests',)}")
    print("-" * 30)

def display_library(papers):
    if len(papers) == 0:
        print("Your library is empty.")
        return

    display_paper_list(papers)

    choice_text = input("Enter the number of the paper to view details, or press Enter to return to menu: ").strip()

    if choice_text == "":
        return
    
    if choice_text.isdigit():
        choice = int(choice_text)
        index = choice - 1

        if index >= 0 and index < len(papers):
            display_paper(papers[index])
        else:
            print("That paper number does not exist.")

    else:
        print("Please enter a number.")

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
    new_notes = input("Enter notes:").strip()
    new_research_problem = input("What research problem does this paper address?").strip()
    new_one_sentence_takeaway = input("What is the one sentence takeaway from this paper?").strip()
    new_why_it_matters = input("Why does this paper matter?").strip()
    new_main_finding = input("What is the main finding of this paper?").strip()
    new_questions = input("What questions did this paper make you ask?").strip()
    new_ideas_sparked = input("What ideas did this paper spark?").strip()
    new_connection_to_interests = input("Hoe does this connect to your interest?").strip()

    new_paper = {    
        "title": new_title,
        "author": new_author,
        "publication_year": new_publication_year,
        "tags": new_tags,
        "status": new_status,
        "notes": new_notes,
        "research_problem": new_research_problem,   
        "one_sentence_takeaway": new_one_sentence_takeaway,
        "why_it_matters": new_why_it_matters,
        "main_finding": new_main_finding,
        "questions": new_questions,
        "ideas_sparked": new_ideas_sparked,
        "connection_to_interests": new_connection_to_interests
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
def save_papers(papers):
    with open('papers.json', 'w') as file:
        json.dump(papers, file, indent=4)   

def load_papers():
    try:
        with open('papers.json', 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []  
    
def migrate_paper_tags(papers):
    for paper in papers:
        if "tags" not in paper:
            old_tag = paper.get("tag", "")

            if isinstance(old_tag, list):
                paper["tags"] = old_tag
            elif old_tag == "":
                paper["tags"] = []
            else:
                paper["tags"] = [old_tag]

        if "tag" in paper:
            del paper["tag"]

    save_papers(papers)
           

def search_papers(papers):
    search_text = input("Search papers: ").strip().lower()

    found_papers = []

    for paper in papers:
        title = paper["title"].lower()
        author = paper["author"].lower()
        tags = get_paper_tags(paper)
        tag_text = ", ".join(tags).lower()
        notes = paper.get("notes", "").lower()
        research_problem = paper.get("research_problem", "").lower()
        main_finding = paper.get("main_finding", "").lower()
        why_it_matters = paper.get("why_it_matters", "").lower()
        one_sentence_takeaway = paper.get("one_sentence_takeaway", "").lower()
        questions = paper.get("questions", "").lower(),
        ideas_sparked = paper.get("ideas_sparked", "").lower()
        connection_to_interests = paper.get(connection_to_interests).lower()

        search_fields = [
            title,
            author,
            tag_text,
             notes,
            research_problem,
            main_finding,
            why_it_matters,
            one_sentence_takeaway,
            questions,
            ideas_sparked,
            connection_to_interests
            ]

        for field in search_fields:
            if search_text in field:
                found_papers.append(paper)
                break

    if len(found_papers) == 0:
        print("No papers found matching your search.")
    else:
        for paper in found_papers:
            display_paper(paper)

def delete_paper(papers):
    if len(papers) == 0:
        print("Your library is empty.")
        return

    display_paper_list(papers)

    choice_text = input("Enter the number of the paper to delete: ").strip()

    if choice_text.isdigit():
        choice = int(choice_text)
        index = choice - 1

        if index >= 0 and index < len(papers):
            removed_paper = papers.pop(index)
            save_papers(papers)
            print(f"Deleted: {removed_paper['title']}")
        else:
            print("That paper number does not exist.")
    else:
        print("Please enter a number.") 

def edit_paper(papers):
    if len(papers) == 0:
        print("Your library is empty.")
        return
    
    display_paper_list(papers)

    choice_text = input("Enter the number of the paper to edit: ").strip()

    if choice_text.isdigit():
        choice = int(choice_text)
        index = choice - 1
        
        if index >= 0 and index < len(papers):
            print(f"Editing: {papers[index]['title']}")
            print("What would you like to edit? ")
            print("1. Title")
            print("2. Author")
            print("3. Publication Year")
            print("4. Tag")
            print("5. Status")
            print("6. Notes")
            print("7. Research Problem")
            print("8. One-Sentence Takeaway")
            print("9. Why It Matters")
            print("10. Main Finding")
            print("11. Questions")
            print("12. Ideas Sparked")
            print("13. Connection to Interests")
            field_choice = input("Choose a field: ").strip()
            if field_choice == "1":
                new_title = input("Enter new title: ")
                papers[index]['title'] = new_title
            elif field_choice == "2":
                new_author = input("Enter new author: ")
                papers[index]['author'] = new_author
            elif field_choice == "3":
                new_publication_year = get_publication_year()
                papers[index]['publication_year'] = new_publication_year
            elif field_choice == "4":
                new_tags = get_tags()
                papers[index]['tags'] = new_tags
            elif field_choice == "5":
                new_status = get_status()
                papers[index]['status'] = new_status
            elif field_choice == "6":
                new_notes = input("Enter new notes: ").strip()
                papers[index]['notes'] = new_notes
            elif field_choice == "7":
                new_research_problem = input("Enter new research problem: ").strip()
                papers[index]['research_problem'] = new_research_problem
            elif field_choice == "8":
                new_one_sentence_takeaway = input("Enter new one-sentence takeaway: ").strip()
                papers[index]['one_sentence_takeaway'] = new_one_sentence_takeaway
            elif field_choice == "9":
                new_why_it_matters = input("Enter new reason why it matters: ").strip()
                papers[index]['why_it_matters'] = new_why_it_matters
            elif field_choice == "10":
                new_main_finding = input("Enter new main finding: ").strip()
                papers[index]['main_finding'] = new_main_finding
            elif field_choice == "11":
                new_questions = input("Enter new questions: ").strip()
                papers[index]['questions'] = new_questions
            elif field_choice == "12":
                new_ideas_sparked = input("Enter new ideas sparked: ").strip()
                papers[index]['ideas_sparked'] = new_ideas_sparked
            elif field_choice == "13":
                new_connection_to_interests = input("Enter new connection to interests:").strip()
                papers[index]['connection_to_interests'] = new_connection_to_interests  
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
    print("9. Library stats")
    print("10. Filter by year")
    print("11. Exit")
          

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

def show_library_stats(papers):
    total_papers = len(papers)
    to_read_count = 0
    reading_count = 0
    read_count = 0

    for paper in papers:
        if paper["status"] == "to read":
            to_read_count = to_read_count + 1
        elif paper["status"] == "reading":
            reading_count = reading_count + 1
        elif paper["status"] == "read":
            read_count = read_count + 1

    print("Library Statistics:")
    print(f"Total papers: {total_papers}")
    print(f"To read: {to_read_count}")
    print(f"Reading: {reading_count}")
    print(f"Read: {read_count}")

# Main program Loop
papers = load_papers()
migrate_paper_tags(papers)

while True:
    show_menu()
    choice = input("Enter your choice: ").strip()

    if choice == "1":
        new_paper = create_paper()

        if new_paper is not None:
            papers.append(new_paper)
            save_papers(papers)
            print("Paper added successfully!")
    elif choice == "2":
        display_library(papers)
    elif choice == "3":
        search_papers(papers)
    elif choice == "4":
        delete_paper(papers)
    elif choice == "5":
        edit_paper(papers)
    elif choice == "6":
        filter_by_status(papers)
    elif choice == "7":
        filter_by_tag(papers)
    elif choice == "8":
        list_all_tags(papers)
    elif choice == "9":
        show_library_stats(papers)
    elif choice == "10":
        filter_by_year(papers)
    elif choice == "11":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")

