a=int(input("enter a number: "))
b=int(input("enter b number: "))
c=int(input("enter c number: "))
d=int(input("enter d number: "))

if(a>b and a>c and a<d):
    print("a is greater: ",a )
elif(b>a and b>c and b>d):
    print("b is greater: ",b)
elif(c>a and c>b and c>d):
    print("c is greater: ",c )
elif(d>a and d>b and d>c):
    print("d is greater: ",d )
else:
    print("invalid number you type")

print("end of programm")
