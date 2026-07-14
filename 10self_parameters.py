class Employe:
    name = "Aaryan"
    id = "22/CSE/01"
    salary = 120000

    # instance method
    def greet(self):
        print(f"The ID is {self.id}, the salary is {self.salary}")


nandan = Employe()
print(nandan.name, nandan.id, nandan.salary)

nandan.greet()
