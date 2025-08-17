class Employee:
    def __init__(self,name):
        self.name=name
        print("object created")

    def display(self):
        print(f"the name of the employee is {self.name}")
    def __del__(self):
        print("objet is destroyed")

e1=Employee("jack")
e1.display()
del e1
e1.display()