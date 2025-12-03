# Global class 
'''
balance = 0 #The varaible

def main():
    print("Balance:", balance)
    deposit(100)
    witdraw(50)
    print("Balance:", balance)

def deposit(n):
    global balance #Making balance
    balance += n

def witdraw(n):
    global balance #Making balance
    balance -= n

if __name__== "__main__":
    main()
    '''

class Account:
    def __init__(self):
        self._balance = 0
    @property
    def balance(self):
        return self._balance
    def deposit(self, n):
        self._balance += n 
    def withdraw(self, n):
        self._balance -= n

    #Basically created a new property called balance, deposit and withdraw, and printing out the balance = deposit + withdraw

def main():
    account= Account()
    print("Balance :", account.balance)
    account.deposit(100.000) #Method created to be property
    account.withdraw(50.000) #Method created to be property
    print("Balance:", account.balance)

main()
    