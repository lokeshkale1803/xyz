# inheritance in python accuring the proeprty of one class to another class

class Animal:               #base class or parent class
    def speak(self):
        return "Animal speaks"  
class Dog(Animal):         #derived class or child class
    def bark(self):
        return "Dog barks"
d=Dog()
print(d.speak())   #inherited method from base class
print(d.bark())    #method of derived class
# output :-







# this is single inheritance
# Another Example

class Vehicle: # Parent Class
    def car(self):
        print("The car model is Tesla")
class Bike(Vehicle): # Child Class (Inherits from Vehicle)
    def model(self):
        print("The bike model is Royal Enfield")
'''
# Using the Parent
v = Vehicle()
print(v.car())
'''
# Using the Child
b = Bike()
print(b.car())   # Works! Inherited from Vehicle
print(b.model()) # Works! Defined in Bike


