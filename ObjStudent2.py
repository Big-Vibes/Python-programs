# classmethod that is instance Method, Ways of modelling a world instance

import random

class Friends:  #To bundle related data.
    houses = ["Anu", "Gbolahan", "Samuel"]

    @classmethod
    def sort(cls, name):
        print (name, "is best of friends with", random.choice(cls.houses))


Friends.sort("Peter")