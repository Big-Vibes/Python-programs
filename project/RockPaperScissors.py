import random

userWin = 0
computerWin = 0
options = ['rock', 'paper', 'scissors']

while True:
    userInput = input("Enter rock, paper, or scissors (or 'exit' to quit): ").lower()
    if userInput == 'exit':
        break
    if userInput not in options:
        print("Invalid input. Please try again.")
        continue   
    randomInput = random.randint(0, 2)
    computerInput = options[randomInput]
    print(f"Computer chose: {computerInput}")

    if userInput == "rock" and computerInput == "scissors":
        print("You win!")
        userWin += 1
    elif userInput == "paper" and computerInput == "rock":
        print("You win!")
        userWin += 1    
    elif userInput == "scissors" and computerInput == "paper":
        print("You win!")
        userWin += 1
    else:
        print("You lose!")
        computerWin += 1

print(f"Final Score:  You: {userWin}, Computer: {computerWin}")
print("Thanks for playing!")
    

