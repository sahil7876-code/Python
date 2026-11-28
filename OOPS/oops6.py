#Default constructor

class Student:
    def __init__(self):
        self.name = "Unknown"
        self.age = 0


s1 = Student()
s1.name = input("Enter Your Name: ")
s1.age = int(input("Enter Your age: "))
print(s1.name)
print(s1.age)