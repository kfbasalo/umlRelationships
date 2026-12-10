
# Parent Class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age

    def get_age(self):
        return self.__age


# Child Class (Inheritance)
class Student(Person):
    def study(self):
        print(self.name, "is studying")


# Creating an object
student1 = Student("Lina", 20)

# Displaying inherited features
print("Name:", student1.name)
print("Age:", student1.get_age(), "(note this age is privately accessed)")

# Calling study method
student1.study()