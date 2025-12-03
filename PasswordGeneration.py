import random
import string

def GeneratePasswords(MinLength, numbers = True, SpecialCharacter = True):
    letters = string.ascii_letters
    digits = string.digits
    special = string.punctuation

    character = letters
    if numbers:
        character += digits
    if SpecialCharacter:
        character += special
    
    pwd = ""

    meetCriteria = False
    hasNumb = False
    hasSpecial = False

    while not meetCriteria or len(pwd) < MinLength:
        newChar = random.choice(character)
        pwd += newChar

        if newChar in digits:
            hasNumb = True
        elif newChar in special:
            hasSpecial = True
        meetCriteria = True
        if numbers:
            meetCriteria = hasNumb

        if SpecialCharacter:
            meetCriteria = meetCriteria and hasSpecial
    return pwd

MinLength = int(input("Enter the minutes Lenght: "))
hasNumb =  input("Do you want to have numbers (y/n)? ").lower() == "y"
hasSpecial =  input("Do you want to have special characters (y/n)? ").lower() == "y"

pwd = GeneratePasswords(MinLength, hasNumb, hasSpecial)
print("The generated password", pwd)
