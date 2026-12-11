# Python reading files (.txt, .json, .csv)

import json

file_path = "C:\\Users\\pc\\Desktop\\Python\\10-file-io\\text1.txt"

try:
    with open(file_path,"r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("That file was not found")
except PermissionError:
    print("You do not have the permision to read that file")