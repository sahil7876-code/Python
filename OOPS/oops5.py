# Parameterized Constructor

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(self.name)
        print(self.age)


n = int(input("Enter how many students"))
for i in range(n):
    name = input("Enter Your Name: ")
    age = int(input("Enter Your age: "))

    s1 = Student(name, age)
    s1.display()