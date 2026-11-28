class Student:
    def __init__(self):
        self.name = 'Sahil'
        self.age = 22

    def display(self):
        print(self.name)
        print(self.age)
    
    def __del__(self):
        print("Constr.. deleted")

s1 = Student()
s1.display()
del s1