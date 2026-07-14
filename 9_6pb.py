with open("file.txt") as f:
    content=f.read()

    if ("python"in content):
        print("yes,  python is present in  content")
    else:
        print("no, paython is not present ")