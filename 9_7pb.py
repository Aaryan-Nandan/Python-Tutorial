with open("file.txt")as f:
    lines=f.readlines()

lineno=1

for line in lines:
    if("python" in line):
        print("python present in lines.line no {lineno} ")
        break
    lineno +=1
else:
    print("Not python present in line ")