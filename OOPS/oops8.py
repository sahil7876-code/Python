# Geeter and Setter
# Student class

class Student:
    def __init__(self, name, marks):
        self.__name = name
        self.__marks = marks

    def get_marks(self):
        return self.__marks

    def set_marks(self, new_marks):
        if 0 <= marks <= 100:
            self.__marks = new_marks
        else:
            print("Invalid Marks")

    def display(self):
        print(self.__name)
        print(self.__marks)


name = input("Enter name ")
marks = int(input("Enter marks "))

s1 = Student(name, marks)
s1.display()

new_marks = int(input('Ente rnew marks:'))
s1.set_marks(new_marks)
print("Updated Marks",s1.get_marks())
