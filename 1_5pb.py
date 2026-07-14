import os  # Import OS module     ---------------mention comment lines

# Path to list ('.' means current directory)
path = '.'

# List all files and folders in the directory
contents = os.listdir(path)  # os.listdir() returns list of names

# Print each item
for item in contents:
    print(item)
