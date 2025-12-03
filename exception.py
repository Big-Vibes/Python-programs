# Exceotion in python: to except error code, Try, except

# try:
#     x = int(input("WHat is x? "))
# except ValueError:
#     print("x is not an Integer")
# else:
#     print(f"x is {x}")
'''
while True:
    try:
        x = int(input("WHat is x? "))
    
    except ValueError:
        print("x is not an Integer")
    else:
        break
print (f"x is {x}")
'''
'''
while True:
    try:
        x = int(input("WHat is x? "))
        break
    
    except ValueError:
        print("x is not an Integer")

print (f"x is {x}")
'''

'''
def main():
    x = g_int()
    print (f"x is {x}")

def g_int():
    while True:
        try:
            return int(input("WHat is x? "))
             
        except ValueError:
            print("x is not an Integer")

main()

def main():
    x = g_int()
    print (f"x is {x}")

def g_int():
    while True:
        try:
            x = int(input("WHat is x? "))
            return x   
        except ValueError:
            pass
        

main()
'''

def main():
    x = g_int("What is x? ")
    print (f"x is {x}")

def g_int(prompt):
    while True:
        try:
            x = int(input(prompt))
            return x   
        except ValueError:
            print("x is not an Integer")
        

main()


