# CAPITALISE YOUR CONSTANT
'''
class Cat:
    MEOWS = 2 #the variable thats constant 
    
    def themeow(self): #creating a method
        for _ in range(Cat.MEOWS): # want the MEOWS variable associatd with the Cat property
            print("meow")
cat = Cat()
cat.themeow()

'''

# hint 

def meow(n: int) -> str:
    """
    Meow n times

    :param n: Number of Time of meow
    :type n: int
    :raise TypeError if n is not an int
    :return: A string of meows, one per line
    :rtype: str    
    """
    return "meow\n" * n

number: int = int(input(" I need this Number of Meow: "))
meows: str = meow(number)
print(meows, end="")
