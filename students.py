# FILE I/O, TO FORMAT IN CSV, ie: to print like columns and rows
# with open("students.csv") as file:
#     for line in file:
#         row = line.rstrip().split(",")
#         print (f"{row[0]} is in {row[1]}")

# with open("students.csv") as file:
#     for line in file:
#         name, house = line.rstrip().split(",")
#         print (f"{name} is in {house}")

'''
# if you want to sort the file
student = []

with open("students.csv") as file:
    for line in file:
        name , house = line.rstrip().split(",")
        student.append(f"{name} is in {house}")

for std in sorted(student):
    print(std)

    '''

# For sorting by the students name and not direct like the example above, and the use of keys, list of dictionary
    # Way 1, to use a funtion that have a name "getname"
# student = []

# with open("students.csv") as file:
#     for line in file:
#         name , house = line.rstrip().split(",")
#         std = {"name":name, "house":house}
#         student.append(std)

# def getname(std):
#     return std["name"]

# for std in sorted(student, key= getname) :
#     print(f"{std['name']} is in {std['house']}")

'''
# way 2,  lamda to create a anonymous function that has no name; to take parameter
student = []
with open("students.csv") as file:
    for line in file:
        name , house = line.rstrip().split(",")
        std = {"name":name, "house":house}
        student.append(std)

for std in sorted(student, key=lambda std: std["house"]):
    print(f"{std['name']} is in {std['house']}")
    '''

# way 3, Using CSV LIBRARY 
import csv
student = []

with open("students.csv") as file:
    reader = csv.DictReader(file)
    for row in reader:
        student.append({"name": row ["name"], "house": row ["house"]})

for std in sorted(student, key=lambda std: std["house"]):
    print(f"{std['name']} is in {std['house']}")


