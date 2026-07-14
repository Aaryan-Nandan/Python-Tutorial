class employee:
    salary=234
    increment=20

    @property    
    def salaryOfIncrement(self):
        return(self.salary+self.salary*(self.increment/100))

    @salaryOfIncrement.setter
    def salaryOfIncrement(self,salary):
        self.increment=((salary/self.salary)-1)*100


e=employee()
# print(e.salaryOfIncrement)   
e.salaryOfIncrement=280.0
print(e.increment)    
