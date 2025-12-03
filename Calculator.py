# To Test. testing in python, make use of pytest 
'''
def main():
    x = int(input("what's x? "))
    print("x squard is", square(x) )

def square(n):
    return pow(n, 2)

# testing
def main():
    x = int(input("what's x? "))
    print("x squard is", square(x) )

def square(n):
    return n * n 

if __name__ == "__main__":
    main()
    '''

def main():
    x = input("what's x? ")
    print("x squard is", square(x) )

def square(n):
    return n * n 

if __name__ == "__main__":
    main()