#Inheritane method in ObJ Oriented Programing, Basically to use 1 function mutiple time
class wizard:
    def __init__(self, name):
        if not name:
            raise ValueError("Missing Name")
        
        ...

class Student(wizard):
    def __init__(self, name, house):
        super().__init__(name)
        self.house= house

    ...

class Department(wizard):
    def __init__(self, name, lecture):
        super().__init__(name)
        self.lecture = lecture

    ...

Uni = wizard("UNIOSUN")
student = Student("Tolu", "Lick")
Falculty = Department("Iya jimom", "DataBase Management system")  