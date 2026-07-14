import os

path = '/'  # or your desired directory

try:
    contents = os.listdir(path)
    for entry in contents:
        print(entry)
except (FileNotFoundError, NotADirectoryError, PermissionError) as e:
    print(f"Error accessing directory: {e}")
