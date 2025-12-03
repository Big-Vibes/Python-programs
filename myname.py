    # FILE I/O to write and read, append, sort, reverse the list from another file or create the
'''
name = input("whats your name? ")

file = open("names.txt", "a" )
file.write(f"{name}\n")
file.close()
'''
# name = input("whats your name? ")

# with open("names.txt", "a" ) as file:
#     file.write(f"{name}\n")

'''
# with open("names.txt","r") as file:
#     for line in file:
#         print("hello,", line.rstrip())
'''
# names = []

# with open("names.txt") as file:
#     for line in file:
#         names.append(line.rstrip())

# for name in sorted(names):
#     print(f"hello, {name}")


# with open("names.txt") as file:
#     for line in sorted(file) :
#         print("hello", line.rstrip())
        
    #    to write in a decending order
names = []

with open("names.txt") as file:
    for line in file:
        names.append(line.rstrip())

for name in sorted(names, reverse=True ):
    print(f"hello, {name}")
