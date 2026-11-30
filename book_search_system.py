
def add_book(book_title, available_books):
    if book_title not in available_books:
        available_books.append(book_title)
def search_book(book_title, availablle_books):
    if book_title in available_books:
        print("'"+book_title+"' is available in the library.")
    print("Sorry, '"+book_title+"' is not available in the library.")
def view_books (available_books):
    print("Available books:", available_books)
available_books=["Harry Potter", "1984", "Pride and Prejudice"]
view_books (available_books)
add_book('The Great Gatsby', available_books)
view_books(available_books)
search_book('1984', available_books)
search_book('The Catcher in the Rye', available_books)