'''
students = [
    {"Name": "Vibes", "hostel":"Marygold"},
    {"Name": "Peter", "hostel":"Marygold"},
    {"Name": "Tolu", "hostel":"lick"},
    {"Name": "Anu", "hostel":"Marygold"},
    {"Name": "Lad", "hostel":"Cystalad"},
]
"""
#line comprehension function
Hostels =[
    std["Name"] for std in students if std["hostel"] == "Marygold" #line compresion
]

for Hostel in sorted(Hostels):
    print(Hostel)
    """
"""
# filter function

def Hostel(s):
    return s["hostel"] == "Marygold"

Hostels = filter(Hostel, students)

for newHostel in sorted(Hostels, key=lambda s: s["Name"]):
    print(newHostel["Name"])
"""
'''
'''
#Dict comprehension
student = ["Tolu", "Vibes", "Peter"]

Stret = {std: "Marygold" for std in student}
print(Stret)
'''

#Enumerate funtion tool kit
student = ["Tolu", "Vibes", "Peter"]

for i, std in enumerate(student):
    print(i +1, std)
