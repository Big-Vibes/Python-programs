
name = input("Type your name: ")
print("welcome", name, "to this adventure game" )

answer = input(
    "you are on a dirt road, it has come to an end and you can go left or right, which way would you like to go? " 
).lower()

if answer == "left":
    answer = input("you come around it, type 'swim' or 'walk.' ").lower()
    
    if answer == "swim":
        print("you swam accross and were eaten by sharks. ")
    elif answer == "walk":
        print("you walk too much, and gassed out, you lost the game.")
    else:
        print("not a valid option, you lose.")

elif answer == "right":
    print("you come to a brige, you cross or you go back.")
    answer = input("Type 'cross' to cross the bridge or 'back' to go back: ").lower()

    if answer == "cross":
        print("you cross the bridge and meet a troll, he asks you to answer a riddle.")
        answer = input("Do you want to answer the riddle? (yes/no) ").lower()
        if answer == "yes":
            print("you answered the riddle correctly and the troll lets you pass, you win!")
        elif answer == "no":
            print("you chose not to answer the riddle, the troll gets angry and throws you into the river, you lose.")
        else:
            print("not a valid option, you lose.")
    elif answer == "back":
        print("you go back and get lost in the woods, you lose.")
    else:
        print("not a valid option, you lose.")

else:
    print("not a valid option, you lose.")