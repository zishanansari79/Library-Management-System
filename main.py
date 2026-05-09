class Library:
    def __init__(self, list_of_books, library_name):
        self.books_list = list_of_books
        self.library_name = library_name
        self.lend_dict = {} # Dictionary to track which book is taken by whom

    def display_books(self):
        print(f"\nWe have the following books in our library: {self.library_name}")
        for book in self.books_list:
            print(f" * {book}")

    def lend_book(self, user, book):
        if book not in self.books_list:
            print("Sorry, we do not have this book in our library.")
        elif book not in self.lend_dict.keys():
            self.lend_dict[book] = user
            print("Lender-Book database has been updated. You can take the book now.")
        else:
            print(f"Book is already being used by {self.lend_dict[book]}.")

    def add_book(self, book):
        self.books_list.append(book)
        print("Book has been successfully added to the library.")

    def return_book(self, book):
        if book in self.lend_dict:
            self.lend_dict.pop(book)
            print("Book returned successfully. Thank you!")
        else:
            print("This book does not belong to our library or wasn't borrowed from us.")

if __name__ == '__main__':
    # Initializing the library
    my_library = Library(['Python Crash Course', 'Rich Dad Poor Dad', 'Harry Potter', 'Algorithms', 'Machine Learning Basics'], "College Central Library")

    while True:
        print(f"\n--- Welcome to the {my_library.library_name} ---")
        print("1. Display Books")
        print("2. Lend a Book")
        print("3. Add a Book")
        print("4. Return a Book")
        print("5. Exit")
        
        user_choice = input("Enter your choice (1-5): ")
        
        if user_choice not in ['1', '2', '3', '4', '5']:
            print("Please enter a valid option.")
            continue
        
        user_choice = int(user_choice)

        if user_choice == 1:
            my_library.display_books()
        elif user_choice == 2:
            book = input("Enter the name of the book you want to lend: ")
            user = input("Enter your name: ")
            my_library.lend_book(user, book)
        elif user_choice == 3:
            book = input("Enter the name of the book you want to add: ")
            my_library.add_book(book)
        elif user_choice == 4:
            book = input("Enter the name of the book you want to return: ")
            my_library.return_book(book)
        elif user_choice == 5:
            print("Thank you for using the library system. Have a great day!")
            break