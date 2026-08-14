class animal:
    def __init__(self,name):
        self.name=name
    
    def speak(self):
        print("Generic anumal sound")
        
class Dog(animal):
    def speak(self):
        print("Meoww gop gop gop")

class Cat(animal):
    def speak(self):
        print("Bhag")
my_dog=Dog("sheru")

class bird(animal):
    def speak(self):
        print("peiu peiu")
