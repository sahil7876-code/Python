#Inheritance
#w/o inheriting

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(self.name)
        print(self.age)

class Teacher:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)




#using inheritance

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(self.name)
        print(self.age)

class Student(Person):
    pass
    #Student class try to find its constuctor if t doesn't find it tries to find parent class and calls it

name = input("Enter Name: ")
age = int(input("Enter Age: "))
s1 = Student(name, age)

s1.display()


#Animal

class Animal:
    def show(self):
        print("Animal is eating")

class Cat(Animal):
    def sound(self):
        print("Cat Meows")

c = Cat()
c.sound()
c.show()

# c can access both child and parent methods
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Student(Person):
    def __init__(self, name, age, roll_no):
        super().__init__(name, age)
        self.roll_no = roll_no

    def display(self):
        print(self.name)
        print(self.age)
        print(self.roll_no)

name = input("Enter Name: ")
age = int(input("Enter Age: "))
roll_no = input("Enter Roll no: ")

s1 = Student(name, age, roll_no)

s1.display()



# Method overriding 

class Animal:
    def sound(self):
        print("ANimal Barks")

class Dog(Animal):
    def sound(self):
        super().sound()
        print("Dog Barks")

d = Dog()
# a = Animal()
# a.sound()
d.sound()   