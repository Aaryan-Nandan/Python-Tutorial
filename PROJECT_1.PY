import random
'''
1  =SNAKE
-1 =WATER
0  =GUN
'''
computer=random.choice([-1,1,0])
youstr=input("Enter your choice: ")
youDict={"s":1, "w":-1, "g":0}
reversedDict={1:"s", -1:"w", 0:"g"}

you =youDict[youstr]

# Buy now we have two (variables) you & computer

print(f"You choose: {reversedDict[you]}\nYour computer choose: {reversedDict[computer]}")

if(computer==you):
    print(" It's DRAW")

else:
    if(computer==1 and you==-1):
        print("you LOSE")
    elif(computer==1 and you==0):
        print("you WIN")
    elif(computer==-1 and you==1):
        print("you WIN")
    elif(computer==-1 and you==0):
        print("you LOSE")
    elif(computer==0 and you==1):
        print("you LOSE")
    elif(computer==0 and you==-1):
        print("you WIN")
    else:
        print("something went WRONG")


        # ----OR-------(by logic )

# if((computer-you)==-1 or (computer-you)==2):
#     print("You LOSE")       
# else:
#     print("You WIN")
