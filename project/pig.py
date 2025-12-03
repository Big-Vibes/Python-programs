import random

def roll():
    min_value = 1
    max_value = 6
    roll = random.randint(min_value, max_value)
    return roll

while True:
    players = input("Enter the number of players(2-4): ")
    if players.isdigit():
        players = int(players)
        if 2 <= players <= 4:
            break
        else:
            print("Please enter a number between 2 and 4.")
    else:
        print("Invalid input. Please enter a number between 2 and 4.")

MaxScore = 10

PlayerScore = [0 for _ in range(players)]

while max(PlayerScore) < MaxScore:
    for playerIdx in range(players):        
        print(f"\n Player number", playerIdx + 1, "'s turn has just started: ")
        print(f"your total score is: ", PlayerScore[playerIdx], " \n")
        currentScore = 0
        # Each player rolls the dice until they roll a 1 or choose to stop

        while True:            
            
            ShouldRoll = input("Do you want to roll the dice? (y/n): ").strip().lower()
            if ShouldRoll != 'y':
                print("Game ended.")
                break
            value = roll()
            if value == 1:
                print("You rolled a 1! , your turn done.")
                currentScore = 0
                break
            else:
                currentScore += value
                print(f"you rolled a: ", value)
                
            print(f"your score is: ", currentScore)
        PlayerScore[playerIdx] += currentScore
        print(f"your total score is: {PlayerScore[playerIdx]}")

MaxScore = max(PlayerScore)
WinIdx = PlayerScore.index(MaxScore) 
print("player number", WinIdx + 1, "wins with a score of", MaxScore)