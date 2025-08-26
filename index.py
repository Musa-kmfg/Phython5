class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

side = Person("Alice", 30)
print(side.name)  
print(side.age)

class Animal:
    def move(self):
        print("The animal moves.")

class Dog(Animal):
    def move(self):
        print("The dog runs.")

class Fish(Animal):
    def move(self):
        print("The fish swims.")

class Bird(Animal):
    def move(self):
        print("The bird flies.")


dog = Dog()
fish = Fish()
bird = Bird()

dog.move()
fish.move()
bird.move()
