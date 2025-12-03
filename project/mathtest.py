import random
import time

OPERATORS = ['+', '-', '*', ]
MIN_OPERAND = 3
MAX_OPERAND = 12
TOTALPROBLEM = 10   

def generate_expression():
    left = random.randint(MIN_OPERAND, MAX_OPERAND)
    right = random.randint(MIN_OPERAND, MAX_OPERAND)
    operator = random.choice(OPERATORS)
    expression = str(left) + " " + operator + " " + str(right)
    answer = eval(expression)
    return expression, answer

wrong = 0
input("Welcome to the Math Test! Press Enter to start...")
print(".............")
startTime = time.time()

for i in range(TOTALPROBLEM):
    expression, answer= generate_expression()
    while True:
        guess = input("Problem #" + str(i+1) + ": " + expression + " = ")
        if guess == str(answer):
            print("Correct!")
            break
        wrong += 1
endTime = time.time()
totalTime = round(endTime - startTime, 2)

print(".................")
print("nice work, you finished the test in ", totalTime , " seconds")