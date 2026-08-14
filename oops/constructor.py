#constructor in Python
# A constructor is a special method in Python classes that is automatically called when an object of the class is created.
# a constructor is used to initialize the object




class person:
    name="lokesh"       #class variable
    
    def __init__(self,age,color,weight):        #constructor method
        self.age=age         #instance variable the insrance variable is used to store the data which is unique for each object
        self.color=color    
        self.weight=weight
        
        
        
p=person(18,"white",80)   #object 1
print(p.name)
print(p.age)


##################### Dont remind it all #####################

#constructor object in the python are
# 1. __init__() this are uesd to initialize the object
# 2. __new__() this are used to create the object
# 3. __del__() this are used to delete the object
# 4. __str__()  this are used to return the string representation of the object
# 5. __repr__()
# 6. __call__()
# 7. __eq__()
# 8. __lt__()
# 9. __gt__()
# 10. __le__()
# __getinfor__()