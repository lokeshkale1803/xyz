#getter and setter using property decoratorx

class Employee():
    
    def __init__(self, name, salary):
        self._name = name
        self._salary = salary
        
        def first_name(self):
            l= self.name.split(" ")[0]
            print(l)
            return l[0]
        
e=Employee("jack",50000)
print(e._name)



'''e.project=6
print(e.project)'''