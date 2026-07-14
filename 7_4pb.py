n=int(input("enter a number: "))

for i in range(2,n):

 if(n%i)==0:
    print("NOT Prime number")
    break
else:
    print("Number is Prime number:")