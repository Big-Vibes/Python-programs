# Check this line of code and practice
'''
def main():

  name = input("whats your name? ")
  hello(name)

def hello(to="world"):
    print("hello,", to)

if __name__ == "__main__":

  main()
'''

def main():

  name = input("Whats your name? ")
  print (hello(name))

def hello(to="world"):
    return f"hello, {to}"

if __name__ == "__main__":

  main()