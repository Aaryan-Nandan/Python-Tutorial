marks=int(input("Enter  your  marks: "))


if(marks<=100 and marks>=90):
    grade="EXCELLENT"

elif(marks<90 and marks>=80):
    grade="marks A"

elif(marks<80 and marks>=70):
    grade="marks B"

elif(marks<70 and marks>=60):
    grade="marks C"

elif(marks<60 and marks>=50):
    grade="marks D"

elif(marks<50):
    grade="marks F"

print("your grade is :",grade)