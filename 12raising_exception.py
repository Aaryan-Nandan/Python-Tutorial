a=int(input("Enter a first number: "))
b=int(input("Enter a second number: "))

if(b==0):
    raise ZeroDivisionError("you cn't take second number as 0 number")
else:
    print(f"division is {a/b}")