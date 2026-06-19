import json

def display_paper(paper):
    status_message = get_status_message(paper['status'])
    print(f"Paper Title: {paper['title']}")
    print(f"Author: {paper['author']}")
    print(f"Publication Year: {paper['publication_year']}")
    print(f"Tag: {paper['tag']}")
    print(f"Status: {paper['status']}")
    print(f"Reading Message: {status_message}")
    print("-" * 30)

def display_library(papers):
    for paper in papers:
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
    new_title = input("Enter paper title: ")
    new_author = input("Enter paper author: ") 
    new_publication_year = get_publication_year()
    new_tag = input("Enter paper tag: ").strip()
    new_status = get_status()

    new_paper = {    
        "title": new_title,
        "author": new_author,
        "publication_year": new_publication_year,
        "tag": new_tag,
        "status": new_status
    }

    return new_paper

def get_status_message(status):
    if status == "read":
        return "You have read this paper."
    elif status == "reading":
        return "You are currently reading this paper."
    else:
        return "You have not read this paper yet."

def save_papers(papers):
    with open('papers.json', 'w') as file:
        json.dump(papers, file, indent=4)   

def load_papers():
    try:
        with open('papers.json', 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []         

papers = load_papers()

def search_papers(papers):
    search_text = input("Search by title, author, or tag: ").strip().lower()

    found_papers = []

    for paper in papers:
        title = paper["title"].lower()
        author = paper["author"].lower()
        tag = paper["tag"].lower()

        if search_text in title or search_text in author or search_text in tag:
            found_papers.append(paper)

    if len(found_papers) == 0:
        print("No papers found matching your search.")
    else:
        for paper in found_papers:
            display_paper(paper)

def delete_paper(papers):
    if len(papers) == 0:
        print("Your library is empty.")
        return

    for index, paper in enumerate(papers):
        print(f"{index + 1}. {paper['title']} by {paper['author']}")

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

while True:
    print("Research Library Menu:")
    print("1. Add paper")
    print("2. View library")
    print("3. Search papers")
    print("4. Delete paper")
    print("5. Quit")
    choice = input("Enter your choice: ").strip()

    if choice == "1":
        new_paper = create_paper()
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
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")

