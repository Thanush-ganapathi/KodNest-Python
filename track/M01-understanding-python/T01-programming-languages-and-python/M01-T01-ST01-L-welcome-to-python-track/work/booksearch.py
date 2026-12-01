def add_book(title,available_books):
    available_books.append(title)

def search_book(title,available_books):
    if title in available_books:
        print(f"{title} is available in the library")
    else:
        print(f"Sorry,{title} is not available in library")

def view_book(available_books):
    print("available books:",available_books)

available_books= ['harry potter','1983','pride and prejudice']
view_book(available_books)
add_book('harry potter',available_books)
view_book(available_books)
search_book('harry potter' ,available_books)
search_book('the catcher',available_books)

       