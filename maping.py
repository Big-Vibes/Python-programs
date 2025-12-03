'''
# Map into class funtion
def main():
    yell("This", "is", "CS50")

def yell(*word):
    uppercase = map(str.upper, word) # mapping into str class funtion
    print(*uppercase)

if __name__ == "__main__":
    main()
    '''

def main():
    yell("This", "is", "CS50")

def yell(*words):
    uppercase = [word.upper() for word in words] #list comprehention 
    print(*uppercase)

if __name__ == "__main__":
    main()