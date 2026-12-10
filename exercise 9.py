
from abc import ABC, abstractmethod


# Abstract Parent Class
class Person(ABC):
    def __init__(self, name, age):
        self.name = name
        self.__age = age  # Encapsulation

    def get_age(self):
        return self.__age

    @abstractmethod
    def role(self):
        pass


# Student Class
class Student(Person):
    def study(self):
        print(self.name, "is studying")

    def role(self):
        print(self.name, "is a student")


# Teacher Class
class Teacher(Person):
    def teach(self):
        print(self.name, "is teaching")

    def role(self):
        print(self.name, "is a teacher")


# Principal Class
class Principal(Person):
    def manage_school(self):
        print(self.name, "is managing the school")

    def role(self):
        print(self.name, "is the principal")


# Creating objects
student1 = Student("Lina", 20)
teacher1 = Teacher("Mona", 30)
principal1 = Principal("Mr. X", 55)


# Placing objects in one list
people = [student1, teacher1, principal1]


# Displaying information using the same role() method
for person in people:
    print("Name:", person.name)
    print("Age:", person.get_age())
    person.role()
    print()