def checkout_book(title,available_books):
    if title in available_books:
        available_books.remove(title)

def return_book(title,available_books):
    available_books.append(title)

def view_books(available_books):
    print("Available Books:",available_books)

available_books= ['harry potter','1984','pride and predujice']
view_books(available_books)
checkout_book('harry potter',available_books)
view_books(available_books)
return_book('harry potter',available_books)
view_books(available_books)

