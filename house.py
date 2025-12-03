# To use Match and case to select which house, read more on this
name = input ("What's your name? ")

# if name == "Ragnar" or name =="Rollo" or name == "Bornjon" :
#     print("peter")
# elif name == "Iva":
#     print("HANDICAP")
# else:
#     print("Who?")

match name:
    case "ragnar" | "iva":
        print("Peter")
    case "Bojorn":
        print("Abbey")
    case _:
        print("who?")
    