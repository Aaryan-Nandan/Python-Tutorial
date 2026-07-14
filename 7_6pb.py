# 5!=1X2X3X4X5

n=int(input("enter a number: "))
product=1
for i in range(1, n+1):
    product=product * i

print(f"factorial of {n} is:  {product}")