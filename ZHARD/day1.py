class Dog:  # We define a class called "Dog"
    species = "Canis familiaris" # A class attribute (shared by all)

    def __init__(self, name, breed):  # The constructor
        self.name = name  # An instance attribute to store the name
        self.breed = breed  # An instance attribute to store the breed

    def bark(self):  # A method (an action the dog can do)
        print(f"{self.name} says Woof!")

# Now, let's create some Dog objects:
my_dog = Dog("Buddy", "Golden Retriever")  # Creating an object
another_dog = Dog("Lucy", "Labrador")     # Creating another object

# We can access their attributes:
print(my_dog.name)        # Output: Buddy
print(another_dog.breed)  # Output: Labrador

# And make them perform actions:
my_dog.bark()             # Output: Buddy says Woof!
print(Dog.species)        # Output: Canis familiaris




class pop:
    species="chamilean"   # this is the class attriburte
    
    def __int__(self,name,bread)
    self.name=name
    self.bread=bread
    
    def bark(self)
        print(f"{self.name}say woof")
        
        
    my_dog=pop