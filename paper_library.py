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
    print(f"Connection to Interests: {paper.get('connection_to_interests', '')}")
    print(f"Future Research: {paper.get('future_research', '')}")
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
    new_connection_to_interests = input("How does this connect to your interests? ").strip()
    new_future_research = input("What future research does this paper suggest? ").strip()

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
        "connection_to_interests": new_connection_to_interests,
        "future_research": new_future_research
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
        questions = paper.get("questions", "").lower()
        ideas_sparked = paper.get("ideas_sparked", "").lower()
        connection_to_interests = paper.get("connection_to_interests", "").lower()
        future_research = paper.get("future_research", "").lower()
        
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
            connection_to_interests,
            future_research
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
            editable_fields = {
                "1": ("title", "Title"),
                "2": ("author", "Author"),
                "3": ("publication_year", "Publication Year"),
                "4": ("tags", "Tags"),
                "5": ("status", "Status"),
                "6": ("notes", "Notes"),
                "7": ("research_problem", "Research Problem"),
                "8": ("one_sentence_takeaway", "One-Sentence Takeaway"),
                "9": ("why_it_matters", "Why It Matters"),
                "10": ("main_finding", "Main Finding"),
                "11": ("questions", "Questions"),
                "12": ("ideas_sparked", "Ideas Sparked"),
                "13": ("connection_to_interests", "Connection to Interests"),
                "14": ("future_research", "Future Research")
                }

            for choice_number, field_info in editable_fields.items():
                field_key = field_info[0]
                field_label = field_info[1]
                print(f"{choice_number}. {field_label}")
                
            field_choice = input("Choose a field: ").strip()
            if field_choice in editable_fields:
                 field_key = editable_fields[field_choice][0]
                 field_label = editable_fields[field_choice][1]

                 if field_key == "publication_year":
                    new_value = get_publication_year()
                 elif field_key == "tags":
                    new_value = get_tags()
                 elif field_key == "status":
                    new_value = get_status()
                 else:
                    new_value = input(f"Enter new {field_label}: ").strip()

                 papers[index][field_key] = new_value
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
    print("11. Review paper")
    print("12. Exit") 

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

def ask_review_question(paper, field_key, question_text):
    current_answer = paper.get(field_key, "")

    if current_answer != "":
        print(f"Current answer: {current_answer}")

    answer = input(question_text).strip()

    if answer != "":
        paper[field_key] = answer

def review_paper(papers):
    if len(papers) == 0:
        print("Your library is empty.")
        return
    
    display_paper_list(papers)

    choice_text = input("Enter the number of paper to review, or press Enter to return to menu: ").strip()

    if choice_text == "":
        return
    
    if choice_text.isdigit():
        choice = int(choice_text)
        index = choice - 1

        if index >= 0 and index < len(papers):
            print(f"Reviewing: {papers[index]['title']}")
            print("Answer each question to review this paper.")
            print("Press Enter to keep the current answer.")
            review_questions = [
                ("research_problem", "What problem is this paper trying to solve? "),
                ("why_it_matters", "Why does this problem matter? "),
                ("main_finding", "What is the main finding? "),
                ("connection_to_interests", "How does this connect to your interests? "),
                ("future_research", "What future research did the paper mention? "),
                ("questions", "What questions did this paper make you ask? "),
                ("ideas_sparked", "What ideas did this paper spark? "),
                ("one_sentence_takeaway", "What is your one-sentence takeaway? ")
            ]

            total_questions = len(review_questions)

            for question_number, question_info in enumerate(review_questions, start=1):
                field_key = question_info[0]
                question_text = question_info[1]

                print(f"Question {question_number} of {total_questions}:")
                ask_review_question(papers[index], field_key, question_text)
                

            save_papers(papers)
            print("Review complete. Answers saved.")
        else:
            print("That paper number does not exist.")
    else:
        print("Please enter a number.")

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
        show_library_stats(papers)
        pause_before_menu()
    elif choice == "10":
        filter_by_year(papers)
        pause_before_menu()
    elif choice == "11":
        review_paper(papers)
        pause_before_menu()
    elif choice == "12":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")

