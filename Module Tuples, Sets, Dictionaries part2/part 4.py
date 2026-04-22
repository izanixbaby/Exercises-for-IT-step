# Create an app Book Collection. 
# Store the following information about books: author, title, genre, year of release, publisher. 
# Provide the possibility to add, delete, search, and replace data. Use a dictionary to store information.


library = {
    "George Orwell": {
        "1984": {
            "genre": "Dystopian, Political Fiction",
            "year_of_release": 1949,
            "publisher": "Secker & Warburg"
        },
        "Animal Farm": {
            "genre": "Satire, Political Fiction",
            "year_of_release": 1945,
            "publisher": "Secker & Warburg"
        }
    },
    "J.K. Rowling": {
        "Harry Potter and the Philosopher's Stone": {
            "genre": "Fantasy",
            "year_of_release": 1997,
            "publisher": "Bloomsbury"
        },
        "Harry Potter and the Chamber of Secrets": {
            "genre": "Fantasy",
            "year_of_release": 1998,
            "publisher": "Bloomsbury"
        }
    }}

print("Welcome to the Book Collection")

x=input("If you want to see our book collection please type yes or no ")

if x == "yes":

    print(library)

# elif x =="no":
else:

    inputa = (input(" Tell me what action you want to take: add, delete, search,replace"))
if inputa == "search":
    inputsearch= input("type your search term")
    for author, book in library.items(): 
        if inputsearch == author:
            print(f"Found author{author}")
        for title, details in book.items():
            if inputsearch == book:
                print(f"Found book{title}by{author}")
            elif inputsearch.lower() in (str(v).lower() for v in details.values()):
                print(f"Found in {title} by {author}: {details}")

   

