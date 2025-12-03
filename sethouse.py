# set class,
students = [
    {"Name": "Vibes", "hostel":"Marygold"},
    {"Name": "Peter", "hostel":"Marygold"},
    {"Name": "Tolu", "hostel":"lick"},
    {"Name": "Anu", "hostel":"Marygold"},
    {"Name": "Lad", "hostel":"Cystalad"},
]

hostels = set()
for std in students:
    hostels.add(std["hostel"])
for hostel in sorted(hostels):
    print (hostel) 
