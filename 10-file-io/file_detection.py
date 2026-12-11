# Python file detection

import os

file_path = "10-file-io/text1"

if os.path.exists(file_path):
    print(f"The location of '{file_path}' exists")

    if os.path.isfile(file_path):
        print("This is a file")
    elif os.path.isdir(file_path):
        print("That is a directory")
        
else:
    print("That location doesn't exists")