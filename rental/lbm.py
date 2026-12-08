class LibraryBook:
    def __init__(self, title, available_copies):
        self.title = title
        self.__available_copies = available_copies

    def get_available_copies(self):
        return self.__available_copies

    def set_available_copies(self, copies):
        if copies >= 0:
            self.__available_copies = copies    

    def borrow_book(self):
        if self.__available_copies > 0:
            self.__available_copies -= 1
            print("Book borrowed")
        else:
            print("No available copy")

    def return_book(self):
        self.__available_copies += 1
        print(f"You returned {self.title}")                

    def display_book(self):
        print(f"Title: {self.title}")
        print(f"Available copies: {self.__available_copies}")

book = LibraryBook("Tales by moonlight", 9)
book.get_available_copies()
book.set_available_copies(54)
book.get_available_copies()
book.borrow_book()
book.get_available_copies()
book.return_book()
book.get_available_copies()
book.display_book()