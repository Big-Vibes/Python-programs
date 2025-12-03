# Name: Computer term Quiz Game
# Type: Str
print ("Welcome to my Quiz Game")
play = input("You want to play a quiz game? (yes/no): ").strip().lower()
if play != "yes":
    print("Okay, maybe next time")
    quit()
print("Great! Let's start the game")
score = 0
    

answers = input("What does CPU stand for? ").strip().lower()
if answers == "central processing unit":
    print("Correct")
    score += 1
elif answers == "cpu":
    print("Correct, but please provide the full form next time")
else:
    print("Incorrect, the correct answer is 'Central Processing Unit'")

answers = input("What does RAM stand for? ").strip().lower()
if answers == "random access memory":
    print("Correct")
    score += 1
elif answers == "ram":
    print("Correct, but please provide the full form next time")
else:
    print("Incorrect, the correct answer is 'Random Access Memory'")

answers = input("What does GPU stand for? ").strip().lower()
if answers == "graphics processing unit":
    print("Correct")
    score += 1
elif answers == "gpu":
    print("Correct, but please provide the full form next time")
else:
    print("Incorrect, the correct answer is 'Graphics Processing Unit'")

answers = input("What does SSD stand for? ").strip().lower()
if answers == "solid state drive":
    print("Correct")
    score += 1
elif answers == "ssd":
    print("Correct, but please provide the full form next time")
else:
    print("Incorrect, the correct answer is 'Solid State Drive'")

print("you got " + str(score) + " questions correct")
print("you got " +str((score /4)*100) + " %")
print("Thanks for playing my quiz game")
# End of the quiz game
# Note: This code is a simple quiz game that asks the user about computer terms and provides feedback based on their answers.
# It uses basic control flow statements to check the user's input and calculate the score.