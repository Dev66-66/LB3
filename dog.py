class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def sits(self):
        return f"{self.name} is sitting"

    def eat(self):
        return f"{self.name} is eating"

    def drink(self):
        return f"{self.name} is drinking"

class Dog(Animal):
    def __init__(self, name, age, breed):
        super().__init__(name, age)
        self.breed = breed

    def eat(self):
        return f"{self.name} the {self.breed} is eating dog food"

    def bark(self):
        return f"{self.name} is barking"

    def __str__(self):
        return f"Name: {self.name}, Age: {self.age} years old, Breed: {self.breed}"

animal = Animal("Unknown animal", 2)
print(animal.eat())

dog = Dog("Max", 3, "Sheepdog")
print(dog.sits())
print(dog.eat())
print(dog.drink())
print(dog.bark())
print(dog.__str__())

