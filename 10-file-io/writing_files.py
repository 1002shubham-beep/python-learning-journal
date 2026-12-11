# Python wtriting files (.txt, .json, .csv)

txt_data = "I like Pizza"

file_path = "10-file-io/pizza.txt"

# try:
#     with open(file_path, "a") as file: # w mode is used to write when the file already exists; x mode is used to write when the file doesn't already exists; a mode is used to append any new data to the existing one
#         file.write("\n"+txt_data)
#         print(f"txt file '{file_path}' was created")
# except FileExistsError:
#     print(f"The file '{file_path}' already exists")

# Working with lists
# employees = ["Eugene","Squidward","Spongebob","Patrick"]
# try:
#     with open(file_path, "w") as file:
#         for employee in employees:
#             file.write(employee)
#             file.write("\n")
# except FileExistsError:
#     print(f"The file '{file_path}' already exists")

# Working with json files
file_path_json = "10-file-io/crusty crab.json"
# import json
# employee = {
#     "name" : "Spongebob",
#     "age" : 30,
#     "job" : "cook"
# }

# try:
#     with open(file_path_json, "w") as file:
#         json.dump(employee,file)
#         print(f"json file '{file_path_json}' was created")
# except FileExistsError:
#     print(f"The file '{file_path_json}' already exists")

# Working with csv files 
file_path_csv = "10-file-io/employees.csv"
import csv
employees = [["Name","Age","Job"],["Spongebob","30","Cook"],["Patrick","37","Unemployed"],["Sandy","27","Scientist"]]

try:
    with open(file_path_csv,"w") as file:
        writer = csv.writer(file)
        for row in employees:
            writer.writerow(row)
        print(f"csv file '{file_path_csv}' was created")
except FileExistsError:
    print("That file already exists")