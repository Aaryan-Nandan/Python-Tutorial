
def swap(x,y):
 return y,x

x=int(input("enter x number : "))
y=int(input("enter y number : "))

print(f"Before value {x} and {y}")
x,y=swap(x,y)
print(f"After value {x} and {y}")

