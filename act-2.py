class Library:
    def __init__(self,list,name):
        self.list=list
        self.name=name
        self.lendbook={}
    
    def displaybooks(self):
        print("we have the following list of books")
        for i in self.list:
            print(i)
    
    def lendbook(self,book,user):
        if book not in self.lendbook.keys():
            print("database has been updated, you can take take the book")
            self.lendbook.update({book:user})
        else:
            print("sorry, book is not available")
    
    def addbook(self,book):
        self.list.append(book)
        print("book added to library")
    
    def retbook(self,book):
        self.lendbook.pop(book)

blist=["python","rick dad poor dad","harry potter","upskill","c++","ikigai"]
books=Library(blist,"library")

user_name = input("Welcome to our library! Please enter your name: ")

while True:
        print(
            f"\nHello {user_name}, welcome to the {books.name} library. Please choose an option:"
        )
        print(
            "1. Display Books\n2. Lend a Book\n3. Add a Book\n4. Return a Book\n5. Quit"
        )
        user_choice = input("Enter your choice to continue: ")

        if user_choice not in ['1', '2', '3', '4', '5']:
            print("Please enter a valid option.")
            continue

        if user_choice == '1':
            books.displaybooks()
        elif user_choice == '2':
            book = input("Enter the name of the book you want to lend: ")
            books.lendbook(user_name, book)
        elif user_choice == '3':
            book = input("Enter the name of the book you want to add: ")
            books.addbook(book)
        elif user_choice == '4':
            book = input("Enter the name of the book you want to return: ")
            books.retbook(book)
        elif user_choice == '5':
            print(f"Thank you for using the library, {user_name}. Goodbye!")
            break