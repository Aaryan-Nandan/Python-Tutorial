n = int(input("Enter a number: "))

class Calculator:
    @staticmethod
    def square(num):
        return num * num

    @staticmethod
    def cube(num):
        return num * num * num

    @staticmethod
    def squareroot(num):
        return num ** 0.5   # correct square root


# call static methods directly
print("Square:", Calculator.square(n))
print("Cube:", Calculator.cube(n))
print("Square Root:", Calculator.squareroot(n))
