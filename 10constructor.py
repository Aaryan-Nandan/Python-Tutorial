class Employe:
    name = "Aaryan"
    id = "22/CSE/01"
    salary = 120000

    def __init__(self): #dunder methodes
        print("I am a student")

    def greet(self):
        print(f"The ID is {self.id}, the salary is {self.salary}")


nandan = Employe()   # this will call __init__()
print(nandan.name, nandan.id, nandan.salary)  # prints attributes
nandan.greet()  # calls greet() method
