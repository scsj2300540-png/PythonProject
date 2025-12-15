from library_module import book

books = {
    "Python 101","Philip Robbins"
    "Data Science", "Jannah Mohd"
}


title = input("Enter book title:")
author = input("Enter book author:")
books[title]= author

with open("book.txt", "w") as file:
    for t, a in books.items():
        file.write(f"{t}:{a}\n")

with open("book.txt","r") as file:
    lines = file.readlines()

print("\nBook List from File:")
for line in lines:
    t, a = line.strip().split(",") 
    b = book (t,a)
    b.display_info()