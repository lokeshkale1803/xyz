# the dunder methods are used to __init__ the class and its objects and also to overload the operators like + , - , * etc.
# Dunder methods are also called magic methods or special methods

class Employee():
    
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
        
        def __str__(self):
            return(f"Employee Name:{self.name},Salary:{self.salary}")     # this is the dunder method     
        
e=Employee("jaack",120000)
print(e.name)