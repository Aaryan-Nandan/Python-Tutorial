# f=open("myfile.txt")
# print(f.read())
# f.close()

# The same statemment can be writen as this.

with open("myfile.txt") as f:
    print(f.read())

    # you don't have explicitly close the file