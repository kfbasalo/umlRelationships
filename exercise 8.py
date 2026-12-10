
from abc import ABC, abstractmethod


# Abstract Parent Class
class Person(ABC):
    def __init__(self, name, age):
        self.name = name
        self.__age = age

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


# Guidance Counselor Class
class GuidanceCounselor(Person):
    def assist_students(self):
        print(self.name, "is assisting students")

    def role(self):
        print(self.name, "is a guidance counselor")


# Creating objects
student1 = Student("Lina", 20)
teacher1 = Teacher("Mona", 30)
principal1 = Principal("Mr. X", 55)
counselor1 = GuidanceCounselor("Ms. Ana", 35)


# Guidance Counselor Information
print("Name:", counselor1.name)
print("Age:", counselor1.get_age())
counselor1.assist_students()
counselor1.role()