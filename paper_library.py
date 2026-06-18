def display_paper(paper):
    status_message = get_status_message(paper['status'])
    print(f"Paper Title: {paper['title']}")
    print(f"Author: {paper['author']}")
    print(f"Publication Year: {paper['publication_year']}")
    print(f"Tag: {paper['tag']}")
    print(f"Status: {paper['status']}")
    print(f"Reading Message: {status_message}")
    print("-" * 30)
    
def create_paper():
    new_title = input("Enter paper title: ")
    new_author = input("Enter paper author: ") 
    new_publication_year = int(input("Enter publication year: "))
    new_tag = input("Enter paper tag: ").strip()
    new_status = input("Enter paper status (to read, reading, read): ").strip().lower() 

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

papers = [
    {
    "title": "The Design of Everyday Things",
    "author": "Don Norman",
    "publication_year": 1988,
    "tag": "human-centered design",
    "status": "to read"
    },
    {
    "title": "Human-Centered AI",
    "author": "Ben Shneiderman",
    "publication_year": 2022,
    "tag": "artificial intelligence",
    "status": "reading"
    }
]


new_paper = create_paper()
papers.append(new_paper)

for paper in papers: 
    display_paper(paper)