class employee:
    company="ITC"
    def show(self):
        print(f"the name is {self.name} salary is {self.salary}")


class programmmer():
    company="ITC infotech"
    def showlanguage(self):
        print(f"the name is {self.name} salary is {self.salary}")

# class programmmer(employee):
#     company="ITC infotech"
#     def showlanguage(self):
#         print(f"the name is {self.name} salary is {self.salary}")

a=employee()
b=programmmer()

print(a.company,b.company)


