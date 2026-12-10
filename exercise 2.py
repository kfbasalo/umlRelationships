class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age  # Private attribute

    # Getter method
    def get_age(self):
        return self.__age

    def display_info(self):
        print("Name:", self.name)
        print("Age:", self.get_age())


# Creating an object
person1 = Person("Lina", 20)

# Displaying information
person1.display_info()


# Reflection:
# It is better to access __age through get_age()
# because it protects private data and controls access.