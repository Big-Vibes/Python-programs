import random
import time

OPERATOR = ["-","+", "*"]
MIN_OPERAND = 3
MAX_OPERAND = 10
TotalProb = 10

def generate():
    left = random.randint(MIN_OPERAND, MAX_OPERAND)
    right = random.randint(MIN_OPERAND, MAX_OPERAND)
    TheOPERATOR= random.choice(OPERATOR)
    exp = str(left) + " " + TheOPERATOR + " " + str(right)
    answer = eval(exp)
    return exp, answer

wrong = 0
input("press enter to start")
print("game start")
startTime = time.time()

for i in range(TotalProb):
    exp, answer = generate()
    while True:
        guess = input("Problem # " + str(i+1) + ": " + exp +"=" )
        if guess == str(answer):
            print("Correct")
            break
        wrong += 1
endtime= time.time()
Totaltime = round( endtime-startTime, 2)

print(".....")
print("You finished the test in", Totaltime ,"second")


