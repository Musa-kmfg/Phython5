Description

This project demonstrates the basics of Object-Oriented Programming (OOP) in Python. It includes:

1. Creating and initializing classes with attributes.
2. Demonstrating inheritance and method overriding (polymorphism).

---

Part 1: Person Class

Defines a simple Person class with:

- Attributes: name and age
- Constructor: Initializes values passed when creating an object
- Object: Creates an instance side with name "Alice" and age 30

python
class Person:
    def _init_(self, name, age):
        self.name = name
        self.age = age


Output:

Alice
30


---

Part 2: Animal Class & Polymorphism

Defines a base class Animal with a method move(), and three subclasses:

- Dog: Overrides move() to print "The dog runs."
- Fish: Overrides move() to print "The fish swims."
- Bird: Overrides move() to print "The bird flies."

This shows polymorphism, where each subclass changes the behavior of the same method.

python
class Animal:
    def move(self):
        print("The animal moves.")


Output:

The dog runs.
The fish swims.
The bird flies.

How to Run
1. Copy the code into a .py file (e.g., oop_assignment.py)
2. Run using Python 3:
bash
python oop_assignment.py


---

Note

There was a small typo in the Person class:  
Change def _init_ → def _init_ (with double underscores)

