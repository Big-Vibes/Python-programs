def main():
    n = int(input("What's n? "))
    for s in Sheep(n):
        print(s)
def Sheep(n):
    for i in range(n):
        yield "#" * 1

if __name__ =="__main__":
    main()
