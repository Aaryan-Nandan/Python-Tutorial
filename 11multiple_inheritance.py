class employee:
    company="ITC"
    name = "default name"
    def show(self):
        print(f"the name is {self.name} company name is {self.company}")

class coder:
    language="python"
    def printlanguage(self):
        print(f"the name is :{self.language}")



class programmmer(employee,coder):
    company="ITC infotech"
    def showlanguage(self):
        print(f"the company is {self.company} language is: {self.language}")

a=employee()
b=programmmer()

b.show()
b.printlanguage()
b.showlanguage()

