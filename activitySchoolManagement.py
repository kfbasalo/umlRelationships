
# Parent Class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print("Name:", self.name)
        print("Age:", self.age)


# Creating an object
person1 = Person("Lina", 20)

# Displaying information
person1.display_info()