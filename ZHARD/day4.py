# imp one

class person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
        
        
    def get_age(self):
        return self._age
    
    def set_age(self,new_age):x
        if new_age>=0 and new_age<=150:
            self._age=new_age
        else:
            print("Invlaid Age")
Person=person("Lokesh",20)
print(Person.get_age()) 

person.set_age(25)
print(Person.set_age())       