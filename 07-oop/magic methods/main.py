# Magic methods = Dunder methods (double underscore) __init__, __str__, __eq__
#                 They are automatically called by many of Python's built-in operations
#                 They allow developers to define or customize the behaviour of objects

class Book:

    def __init__(self,title,author,num_pages):
        self.title = title
        self.author = author
        self.num_pages = num_pages

    def __str__(self):
        return f"'{self.title}' by {self.author}"

    def __eq__(self,other):
        return self.title == other.title and self.author == other.author

    def __lt__(self,other):
        return self.num_pages < other.num_pages
    
    def __gt__(self,other):
        return self.num_pages > other.num_pages

    def __add__(self, other):
        return self.num_pages + other.num_pages

    def __contains__(self,keyword):
        return keyword in self.title or keyword in self.author

    def __getitem__(self, key):
        if key == 'title':
            return self.title

book1 = Book("The Practicing Mind", "Thomas M. Sterner",170)
book2 = Book("Attitude is Everything","Jeff Keller",144)
book3 = Book("Ghosts of The Silent Hills","Anita Krishan",312)
book4 = Book("Attitude is Everything","Jeff Keller",144)

print(book1)
print(book2)
print(book3)
print(book4)
print(book2 == book4)
print(book1<book2)
print(book1>book2)
print(book1+book2)
print("Ghosts" in book3)
print(book2['Attitude'])