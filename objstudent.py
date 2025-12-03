# changing syntax of tuple, dict, list, dict are mutable

'''
def main():
    student = getstudent()
    if student [0] == "Tolu":
        student[1] = "Lick"
    print (f"{student[0]} from {student[1]}")

def getstudent():
    name = input("Name: ")
    house = input("House: ")
    return (name, house)
    # return [name, house] #list

if __name__ == "__main__":
    main()
    '''
'''
def main():
    student = getstudent()
    if student["name"] == "Tolu":
        student["house"] = "Lick"
    print (f"{student['name']} from {student['house']}")

def getstudent():
    name = input("Name: ")
    house = input("House: ")
    return {"name":name, "house": house}  #Dict 

if __name__ == "__main__":
    main()
'''
#using/creating  class, classes comes with method
'''
class Student:
    def __init__(self, name, house, food): #init methd (Initailisation method)
        if not name:
            raise ValueError("Missing name") #raising exception
        if house not in ["MaryGold", "Lick", "Transformer"]:
            raise ValueError ("invalid House")
        self.name = name
        self.house = house
        self.food = food
    
    def __str__(self): #to print the student using str method
        return f"{self.name} from {self.house}"
    
    def cook(self): #Created Method inside of a class
        match self.food:
            case "Spag":
                return "Crsipy"
            case "Beans":
                return "Supper"
            case "Rice":
                return "Best Naija Food"
            case _:
                return "None"

def main():
    student = getstudent()
    print ("Your Best food")
    print (student.cook())

def getstudent():
    name = input("Name: ") #adding attributes like name
    house= input("House: ") #adding attributes like house
    food = input("Food Type:")
    student = Student(name, house, food) #creating Obj from class using the Student(), constuction call
    return student

if __name__ == "__main__":
    main()[ ]
'''

'''
class Student:
    def __init__(self, name, house): #init methd (Initailisation method)
        if not name:
            raise ValueError("Missing name") #raising exception
        self.name = name
        self.house = house
        
    
    def __str__(self): #to print the student using str method
        return f"{self.name} from {self.house}"
    
    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, name):
        if not name:
            raise ValueError ("Missing name")
        self._name = name
    
    #to prevent programmers from changing your attributes, getter and setter to setup functions for prgmers
    
    #getter
    @property
    def house(self):
        return self._house
    
    #setter
    @house.setter
    def house(self, house):
        if house not in ["MaryGold", "Lick", "Transformer"]:
            raise ValueError ("invalid House")
        self._house = house
    
def main():
    student = getstudent()
    # student.house= "School Area, Osun State"
    print (student)

def getstudent():
    name = input("Name: ") #adding attributes like name
    house= input("House: ") #adding attributes like house
    student = Student(name, house) #creating Obj from class using the Student(), constuction call
    return student

if __name__ == "__main__":
    main()

    '''

class Student:
    def __init__(self, name, house): #init methd (Initailisation method)
        self.name = name
        self.house = house
        
    
    def __str__(self): #to print the student using str method
        return f"{self.name} from {self.house}"
    @classmethod
    def get(cls):
        name = input("Name: ") #adding attributes like name
        house= input("House: ") #adding attributes like housel
        return cls(name, house)
    
def main():
    student = Student.get()
    # student.house= "School Area, Osun State"
    print (student)



if __name__ == "__main__":
    main()