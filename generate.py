# To Import code, Import other people code in our own code

'''
from random import choice

coin = choice(["heads", "tails"])
print(coin)
'''

# import random

# coin = random.choice(["heads", "tails"])
# print(coin)
'''
import random

choice = random.randint(1, 10)
print(choice)
'''

import random

shuffle = ["jack", "peter", "abey"]
random.shuffle(shuffle)
for card in shuffle:
    print(card)