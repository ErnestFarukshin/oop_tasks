class Book:
    def __init__(self, inventory_id, title):
        self.inventory_id = inventory_id
        self.title = title

class Reader:
    def __init__(self, reader_id, name):
        self.reader_id = reader_id
        self.name = name
        self.books_collection = []

class Library:
    def __init__(self):
        self.readers = []
        self.library_books = {}

    def add_book(self, book):
        if book in self.library_books:
            raise ValueError("такая книга уже есть в библиотеке")
        self.library_books[book] = 0
        # 0  - свободна книга
        # 1 - занята книга

    def register_reader(self, reader):
        for r in self.readers:
            if r.reader_id == reader.reader_id:
                raise ValueError("этот читатель уже зарегистрирован")
        self.readers.append(reader)

    def find_book(self, inventory_id):
        for book in self.library_books:
            if book.inventory_id == inventory_id:
                return book
        raise ValueError("такой книги нет в библиотеке")

    def find_reader(self, reader_id):
        for r in self.readers:
            if r.reader_id == reader_id:
                return r
        raise ValueError("читатель не зарегистрирован в библиотеке")


    def lend_book(self, inventory_id, reader_id):
        book = self.find_book(inventory_id)
        reader = self.find_reader(reader_id)
        if self.library_books[book] == 0:
           self.library_books[book] = 1
           reader.books_collection.append(book) 
        else:
            raise ValueError ("книга занята")

    def return_book(self, inventory_id, reader_id):
        reader = self.find_reader(reader_id)
        f = 0
        for book in reader.books_collection:
            if book.inventory_id == inventory_id:
                self.library_books[book] = 0
                reader.books_collection.remove(book)
                f = 1
        if f == 0:
            raise ValueError("этой книги нет у читателя")

    def available_books(self):
        books = []
        for book in self.library_books:
            if self.library_books[book] == 0:
                books.append(book)
        return books

library = Library()
book = Book("B1", "Рассказы")
reader = Reader("R1", "Анна")
library.add_book(book)
library.register_reader(reader)
library.lend_book("B1", "R1")
print(book in library.available_books())
library.return_book("B1", "R1")
print(book in library.available_books())


        
