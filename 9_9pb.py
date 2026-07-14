with open ("copy_this.txt") as f:
    content1=f.read()

with open ("this.txt") as f:
    content2=f.read()

    if(content1==content2):
        print("Yes, both content is identical")
    else:
        print("No, both content is Not identical")
