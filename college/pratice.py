"""a="lokesh"
print(a[::2]) """

'''
x=5
if x>10:
    print("x is greater than 10")
elif x > 5:
    print("x is greater than 5 but not than 10")
elif x==5:
    print("x is exatly 5")
else:
    print("tera kuch nhi hi sakta")
    
 
'''
   
'''   
def user(name):
    print("hola,"+name + "!")
    
    
user("john")'''



'''
k="I am, a boy "
j=k.split(",")
print(j)'''





'''l=[10,20,30,40,50,60]
l.append(100)
print(id(l))'''


# append,pop,insert etc
'''
a=[1,2,3,4,5]
b=[6,7,8]

a.extend(b)
print(a)    '''


'''
s1={10,20,30,40}
s1.add(50) # this element can u be added any where in the set as randomly
print(s1'''


'''
a=10
b=20

c=input("enter ur number :")

if (a==b):
    print("Hai")
else:
    print ("nhi hai")'''
    
'''    
a=10
b=20
print(b is a) '''


'''
a=100
b=50

c=input("Enter ur choise 50 or 100 :")
if a>b: # these : define the condition is eneded
    print("a is greteer than b ",+a)
    print("A is evergreen",+b)
else:
    print("To rehendo fir")'''
    
    
    
    
'''
name = input("Enter your name: ") 
age = int(input("Enter Your age: "))
print(name,age)
if(age>=18):
    print("U are  elligable for license")
else:
    print("U are not elligable for license")'''
    
    
'''    
name = input("Enter Your Name :")
age = int(input("Enter Your Age :"))
print("Hello ",name,age)
if(age>=50):
    print("Bhai Yo to amir hai")
else:
    print("Garib")
'''


'''i=0
while(i<=10):
    print(i)
    i=+1'''
    
    
    
    
    
'''    
l=[10,20,30,40,50]

for i in l: #if these case if for is completion its iteration then only the else part will be execute else it is not gpoing to 
    print(i)
    if i==40:
        break #these break statement will force fully stop the loop 
else:
    print("These for loop exits completly")'''
    
    
    
    
    
'''    
a=int(input("Ente the number u want ot check:"))   
print("Even number :")
    if i%2==0:
        print("Even")
    else:
        print("ODD")'''
        
'''        
even=[]
odd=[]

for i in range(1,11):
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
print(even)

print(odd)
'''

# remain above even adn odd wala


'''
a=int(input("Bhai jaldi number dal de kuch to bhi"))


if a<50:
    print("sach main kay")
elif a==200:
    print("aare baap re")
else:
    print("na tera na mera")
'''

'''
even=[]
odd=[]

for i in range(1,11):
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
print(even)
print(odd)'''




'''
# 1. Defining the function
def say_hello():
    # Everything indented is part of the function
    print("Hello there!")
    print("Welcome to learning functions.")

# 2. Calling (using) the function
# The code above won't do anything until we "call" it.
say_hello() 
say_hello() # We can call it as many times as we want!
'''


'''
name=input("Enter ur name :")
surname=input("Enter ur surname :")

print(f"hey {name},and mine surnmae is {surname}")'''




# Funcation
# which perform for the repetative performing the task 
'''
def say_hello():

    print("Hello .!")
    print("Bye")

say_hello()
say_hello()
say_hello()
say_hello()'''






'''

a=int(input("Enter your age :"))

if a>18:
    print("Bro ur eligable for licence :")
elif a==18:
    print("Bach gaya sala :")
else :
    print("Aagli baar aana ha")
'''


# Switch case
'''
status=400

match status:
    case 1:
        print("Aabhai hai kya")
    case 2:
        print("Abhi to nahi hoga")'''
        
        
        
'''

# For Loop

fruits=['apple','banana','mangoes']

for fruit in fruits:
    print(fruits)'''
    
    
    


'''

name=input("Enter your name :" )
city= input("Enter ur city :")

print(f"Hey i'm {name} ,and im from {city} ")'''




'''
x=10
y=20

print(f"The sum of  x is {x} and the sum of y is {y} ")'''




'''
def greet(name):
    return f"hello,(name)"

print(greet('lokesh'))'''





'''
def add (a,b):
    return a+b
print(add(1,2)) '''



'''
def factorial(n):
    if n==1:
        return 1
    return n*factorial  (n-1)
print(factorial(5))'''










# Most Imp topic
'''
x=10       #Global Variable
def my_fun():   #defined the function
    x=20    # Local Variable
    print(x)
my_fun()    #calling the function

print(x)'''