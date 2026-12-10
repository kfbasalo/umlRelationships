
# Parent Class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age

    def get_age(self):
        return self.__age


# Child Class
class Teacher(Person):
    def teach(self):
        print(self.name, "is teaching")


# Creating an object
teacher1 = Teacher("Mona", 30)

# Displaying inherited features
print("Name:", teacher1.name)
print("Age:", teacher1.get_age(), "(note this age is privately accessed)")

# Calling teach method
teacher1.teach()