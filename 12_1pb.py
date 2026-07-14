try:
    with open  ("file.txt","r")as f:
        print(f.read())
except Exception as e:
    print(e)

try:
    with open  ("1file.txt","r")as f:
        print(f.read())
except Exception as e:
    print(e)

try:
    with open  ("2file.txt","r")as f:
        print(f.read())
except Exception as e:
    print(e)        

print("thank you")    