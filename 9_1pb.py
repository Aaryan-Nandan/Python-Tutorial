
f=open("poem.txt")
content=f.read()
if("twinkle" in content):
    print("yes peresent in content")
else:
    print("not peresent in content")
f.close()
    
  