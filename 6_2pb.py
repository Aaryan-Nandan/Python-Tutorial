math=int(input("enter  maths marks: "))
science=int(input("enter  science marks: "))
english=int(input("enter  english marks: "))

marks=math+science+english

percentage=((marks)/300)*100

print("percentage of 4 subjects",percentage,"%" )

if(percentage>=40 and math>=33 and science>=33 and english>=33):
    print("student is pass the exam" )

else:
    print("you are fali in exam try next years")


print("Total marks is obtained =",marks)