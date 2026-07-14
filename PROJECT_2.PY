import random
n=random.randint(1,100)
a=-1
guess=1
while(a!=n):
    a=int(input("Guess the  number : "))
    if(a>n):
        print("lower number plzz")
        guess+=1
    elif(a<n):
        print("higher number plzz")
        guess+=1
print(f"guess number is {n} correct {guess} attempt")    
