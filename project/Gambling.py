import random


MaxLine = 3
MaxBet = 100
MinBet = 1

ROWS = 3
COLS = 3

SYMBOL= {
    "A": 2,
    "B": 4,
    "C": 6,
    "D": 8
}

SYMBOLVALUES= {
    "A": 5,
    "B": 4,
    "C": 3,
    "D": 2
}


def CheckWinning(columns, Lines, bet, values):
    winnings= 0
    winningsLine = []
    for line in range(Lines):
        symbol = columns[0][line]
        for column in columns:
            symbolTOcheck = column[line]
            if symbol != symbolTOcheck:
                break
        else:
            winnings += values[symbol] * bet
            winningsLine.append(line + 1)
    
    return winnings, winningsLine

def GetSlotSpin(row, col, symb):
    AllSymbols = []
    for symbol, SYMBOL in symb.items():
        for _ in range(SYMBOL):
            AllSymbols.append(symbol)
    
    columns = []
    for _ in range(col):
        column = []
        CurrentSymbol = AllSymbols[:]
        for _ in range (row):
            value = random.choice(CurrentSymbol)
            CurrentSymbol.remove(value)
            column.append(value)

        columns.append(column)
    return columns

def printSlotSpin(columns):
    for row in range(len(columns[0])):
        for i, column in enumerate(columns):
            if i != len(columns) -1:
                print(column[row], end= "|" )
            else:
                print(column[row], end="")
        print()


def deposit():
    while True:
        amount = input("What would you like to deposit?  $ ")
        if amount.isdigit():
            amount = int(amount)
            if amount > 0:
                break
            else:
                print("Amount must be greater than 0. ")
        else:
            print("Please enter a number.")
    return amount

def GetNumberOfLine():
    while True:
        Line = input("Enter the number of lines to bet on (1-"+ str(MaxLine) + ")? ")
        if Line.isdigit():
            Line = int(Line)
            if 1 <= Line <= MaxLine:
                break
            else:
                print("Enter a vallid number of lines.")
        else:
            print("Please enter a number.")
    return Line

def GetBet():
    while True:
        amount = input("What would you like to bet on each line?  $ ")
        if amount.isdigit():
            amount = int(amount)
            if MinBet <= amount <= MaxBet:
                break
            else:
                print(f"Amount must be between ${MinBet} - ${MaxBet}. ")
        else:
            print("Please enter a number.")
    return amount

def Spin(balance):
    Lines = GetNumberOfLine()
    while True:   
        bet = GetBet()
        TotalBet = bet * Lines
        if TotalBet > balance:
            print(f"You do not have enough to bet that amount, your current balance is ${balance}")
        else:
            break

    print(f"You are betting ${bet} on {Lines} lines. Total bet is equal to: ${TotalBet} ")

    slots = GetSlotSpin(ROWS, COLS, SYMBOL)
    printSlotSpin(slots)
    winnings, winningsLine =CheckWinning (slots, Lines, bet, SYMBOLVALUES)
    print(f"you won ${winnings}.")
    print(f"you won on lines: ", *winningsLine)
    return winnings - TotalBet

def main():
    balance = deposit()
    while True:
        print(f"Current balance is $ {balance}")
        spin = input("press enter to play (q to quit).")
        if spin =="q":
            break
        balance += Spin(balance)

    print(f"You left with ${balance}")

main()