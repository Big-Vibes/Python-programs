from cryptography.fernet import Fernet
# This script allows users to securely store and retrieve passwords using a master password.

def Loadkey():
    '''
    # """Load the previously generated key."""
    # return open('key.key', 'rb').read() 
    '''
    file = open('key.key', 'rb') 
    key = file.read()
    file.close()
    return key



usermpwd = input("What is the master password? ")

# key = Loadkey() + usermpwd.encode() # to add user master password (KDF) its must be advance
key = Loadkey()
  # Combine the loaded key with the user password
# Create a Fernet object with the combined key
fernet = Fernet(key)

'''
def write_key():
    key = Fernet.generate_key()
    with open('key.key', 'wb') as key_file:
        key_file.write(key) 
    '''



def view():
    with open ('password.txt', 'r') as files:
        for line in files.readlines():
            data = line.rstrip()
            user, passw = data.split("|")
            print("user: ", user , ", password: ", fernet.decrypt(passw.encode()).decode())

def add():
    name = input("Account name: ")
    pwd = input("Password: ")

    with open ('password.txt', 'a') as files:
        files.write(name +"|" + fernet.encrypt(pwd.encode()).decode() + "\n")

while True:
    mode = input("would you like to add a new password or view existing ones(view, add ), pres 'q' to quit ").strip().lower()

    if mode == "q":
        break
    if mode == "view":
        view()
    elif mode == "add":
        add()
    else:
        print("Invalid option. Please choose 'view' or 'add'.")
        continue