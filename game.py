import random

COLORS = ["R", "G","B","Y","W","0"]
TRIES = 10
CODE_LEN = 4

# code in to list. and be in range of CODE_LEN
# make it randon to pick from COLORS and append to code
def generate_code():
    code = []

    for _ in range (CODE_LEN):
        color = random.choice(COLORS)
        code.append(color)
    return code

# user in put their guess color
# check if guess in the range of CODE_LEN
# check if color selected is in COLORS

def Guess_Code():

    while True:
        guess = input("Guess: ").upper().split(" ")

        if len(guess) != CODE_LEN:
            print(F"you must guess {CODE_LEN} colors.")
            continue
        for color in guess:
            if color not in COLORS:
                print(f"invalid color: {color}. Try again")
                break
        else:
            break

    return guess

# check the correct position

def check_code(guess, real_code):
    color_counts = {}
    correct_pos = 0
    incorrect_pos = 0

    for color in real_code:
        if color not in color_counts:
            color_counts[color] = 0
        color_counts[color] += 1
    
    for guess_color, real_color in zip(guess, real_code):
        if guess_color in real_color:
            correct_pos += 1
            color_counts[guess_color] -=1

    for guess_color, real_color in zip(guess, real_code):
        if guess_color in color_counts and color_counts[guess_color] > 0:
            incorrect_pos += 1
            color_counts[guess_color] -= 1
    
    return correct_pos, incorrect_pos

def game():
    print(f"Welcome to the Game, You have{TRIES} to guess the code....")
    print("the Valid colors are" , *COLORS)
    code = generate_code()

    for attempt in range(1, TRIES + 1):
        guess = Guess_Code()
        correct_pos, incorrect_pos = check_code(guess, code)

        if correct_pos == CODE_LEN:
            print(f"You guessed the code in {attempt} tries!")
            break

        print(f"Correct posistion: {correct_pos} | Incorrect position {incorrect_pos}")
    else:
        print(f"You ran out of tries, the code was:", *code)

if __name__ == "__main__":
    game()
