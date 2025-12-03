# Use of dictionary {} and list[], and representation of data structure

# students = ["Peter", "Ay0", "Lad", "Blaze"]
# print(students[2])

# for st in students:
#     print(st)

# for st in range(len(students)):
#     print(st +1 , students[st])

# hostel = ["smallGate", "sasa", "smalGate", "Sabo"]

'''
#Dictionary in react
students = {"Peter":"smalGate",
             "Ayo" :"sasa",
               "Lad" :"smalGate", 
               "Blaze": "Sabo"
               }
# print (students["Peter"])
# print (students["Ayo"])

for st in students:
    print(st , students[st], sep=", ")
'''

students = [
    {"name": "peter", "Hostel": "Marigold", "Color": "Blue"  },
    {"name":"ayo", "Hostel":"Bighouse" , "Color": "Red" },
    {"name":"tolu", "Hostel":"Sasa" , "Color": "Green" },
    {"name":"Lad", "Hostel": "Christalag" , "Color": None}
]

for st in students:
    print(st["name"], st ["Hostel"], st["Color"], sep=", ")



