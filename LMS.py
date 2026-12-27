class Book:
    library='City Library'
    def __init__(self,title,author,pages):
        self.title=title
        self.author=author
        self.pages=pages
    def book_details(self):
        return f'Book name is {self.title} and author name is {self.author} and has {self.pages} pages'
    def __str__(self):
        #return f'Book name is {self.title} and author name is {self.author} and has {self.pages} pages'
        return self.book_details() #we can also do like this as well
    def get_info(self):
        return self.title,self.author

b1=Book('Python Basics','Guido',300)
b2=Book('Python Advanced Topics','Guido',350)

#changing already declared class variable
Book.library='Town Library' 

b1.library='My shelf'

#print(b2.book_details())
print(b1)
t,a=b1.get_info()
print(t,a)
print(b1.library)
print(b2.library)
print(Book.library)
print(b1.__dict__)
del b1.library
print(b1.__dict__)