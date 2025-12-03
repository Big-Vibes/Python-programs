'''
# Dict unpacking

def total(gold,sui,sol):
    return (gold *17 + sui) *29 +sol

funds = {"gold" : 10 ,"sui" : 50,"sol": 25}

print(total(**funds), "crypto") # for dic unpacking
'''
'''
#list upacking
# define a function to cal the total numb of crypto

def total(gold,sui,sol):
    return (gold *17 + sui) *29 +sol

funds = [100,51, 21]

print(total(*funds), "crypto") # for list unpacking *

'''
'''
def f(*args, **kwargs):
    print("Crypto", kwargs)

f(sol = 30, dui = 23, full = 23 )

'''

# used to implementing the print function