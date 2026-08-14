# class is blueprint of object



class bike:             #we have created a class here
    company="atlas"     #class variable
    
    def profit(self):       #function inside class is called method 
        return 150      #method
b=bike()                #creating object of class bike

print(b.company)        #accessing class variable using object        


e2=bike()
print(e2.profit())      #accessing method using object  # we have took the self in the function

#output :- Atlas 150










# Example 2
'''
clasTata"s car:
    company="
    
    def color(self):
        return "white"
    
c=car()
print(c.company)    

c1=car()
print(c1.color())  '''









# Expample 3
'''

class person:
    name="lokesh". #class variable
    
    def color(self):  
        color="white"
p=person()
print(p.name)
p1=person()

print(p1.color())'''