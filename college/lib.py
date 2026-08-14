"""a=100 
b=200# thiss is the one line comment
c=300 
print(a)
"""

#data types 


#import keyword
#print(keyword.kwlist)

#print('I am a " nigga.') #the msg is of string datatype "" quotation can be vice versa ''

#print('I am\\ boy') #if we gave 2 backward slash it will give 1 


#mountain pattern

"""s=""lokesh""
print(type(s))"""


#a="lokesh" 




"""a="abhay"
print("0----->",a[0])
print("1----->",a[1])
print("2----->",a[2])
print("3----->",a[3])
print("4----->",a[4])
"""


"""a="abhay"
print("0----->",a[0])
print("1----->",a[-1])
print("2----->",a[-2])
print("3----->",a[-3])
print("4----->",a[-4])"""

#positive slicing without array is not possible slicing
"""a="lokesh"
print(a[0:4]).    #positive slicing
"""


#reverse slincing
"""a="lokesh"
print(a[-4:-1])  
print(len(a))
print(a[:])
print(a[2:])
print(a[:4])
"""


#extended slicing /advance slicing 
"""print(a[0:len(a):3])
"""



"""print(a[::-1]) #this string get reverse

"""


#id,len,type  predefine data type

"""c="shegaon"
print(id(c))
"""


"""
c="Shegaon"+"mauli"
print(id(c))

list=["abhay","Varad"]
print(list)
"""




#string hetrogeneous and homogenrous


# Taking the input from the user
"""
name = input("Enter your name: ") 
print("Hello", name)
"""


#conditional Statement

"""x = 10
if x > 5:
    print("x is greater than 5")
"""

"""x=10
if x>5:
    print("Greater")
else:
    print("Smaller")
    """
    
    
    
"""    
a=10
if(a>54):
    print("Greter")
else:
    print("Smaller")
    """
    
    
    
"""x = 5
if x > 10:
    print("x is greater than 10")
elif x > 5:
    print("x is greater than 5 but not more than 10")
elif x == 5:
    print("x is exactly 5")
else:
    print("x is less than 5")"""
    
    
    #function in the python

#defining the function

"""def greet(name):
    return f"Hello,(name)!"""
    
    
    
    
    #calling a functionn
    
"""print(greet("Alice"))
"""    
    
    #function with a default argument
    
"""    
def greet(name):
    return f"Hello,(name)!"""
    
    
    #String formating 
"""    
name = "lokesh"
age = 21
print("My name is {} and I am {} years old.".format(name, age))
# Output: My name is lokesh and I am 21 years old."""


#using range

"""for i in range(3):
    print(i)"""

#list of variables used in string associated with data type

"""
h="me"
print(dir(h))"""


"""

j="i am a boy"
x=j.count('a') #this is the built in method 
print(x)
print(j.capitalize())
print(j.upper())
print(j.casefold())
print(j.index('a'))



#finding the index

c=j.rindex('a')  #it used to find the right most appearence of letter
print(c)


g=j.upper
print(id(j)) #if the data type is immutable if we perform some operation(single space) python interpreter creates it's new instanace for seperate location 
print(id(g))


k=j.find('z') #in the string the z is not available in find it gives the negative value as -1
print(k)

"""


#

"""
j="i am a boy."
print(j.startswith('i')) # this will going to print boolean value

print(j.endswith('.')) 
"""

#the methods staring with is gives or returns boolan values always

"""
k="I am, a boy "
j=k.split(",")
print(j)

w=" ".join(k)
print(w)
"""



############# LIST ##############. []
# homo+hetro
# mutable
#array--->index---->slicing
# insertion order is maintained


#                      [10,20,30,40,50,60]
#                        0. 1. 2. 3. 4  5

# l=[10,20,30,40,50,60]


"""print(type(l))
print(l[0:4])
print(l[0:2])
print(l[-1]) # this is going to print form left hand side
print(l[-4:1])



print(l[::1])

"""


#this is append
"""
l=[10,20,30,40,50,60]

l.append(100)
print(id(l))
print(l)"""


#list aliasing and shallow copying 
"""
l=[10,20,30,40,50]
l1=[100,200,300]

l.extend(l1) # l1 must be list only 
print(l)"""



# this is the list extended 
"""
a=[1,2,3,4,5]
b=[6,7,8]

a.extend(b)
print(a)"""


#clear
"""
l.clear()
print(l)"""


#insert

"""l=[10,20,30,40,50]
l.insert(1,1000) # the previsious element is shifted to right index
print(l)"""


#pop

"""l=[10,20,30,40,50]
k=l.pop(2)
print(k)"""


#remove
"""
l=[10,20,30,40,50]
k=l.remove(2)
print(k)"""

#sort
"""
l=[10,20,30,40,50]
l.sort(reverse=True)
print(l)"""



#t=(1,2,3,4,5)
"""
print(type(t))
print(t[0])
print(t[1])
print(t[2])
print(t[3])
print(t[4])
print(t[0:3])
print(t[1:len(t):2])

"""

#count
"""
t=(10,20,30,40,50)
print(t.count(20))
print(t.index(30))"""

#

"""l=[1]
print(type(l))

t=[1,] # if there is a commma after the 1 it is tuple if it is not then it is a int
print(type(t))"""


 ########################.  SET.   ########################. {}
 
 #homo+hetro
 #no insertion order is maintain cannnot be used as a array and slicing is not possible
 #duplication is not allowed
 #mutable data type
 #
 
''' 
f={10,20,30,40,50,60,60,60,60}
print(type(f))
print(f)

print(dir(f)) # this is going to show which method or can be applicaable 
'''

# added element
'''
s1={10,20,30,40}
s1.add(50) # this element can u be added any where in the set as randomly
print(s1)'''
 
 #discard element
""" 
x=s1.discard(200)  
print(s1)
 """
 
 
#pop element

'''
x=s1.pop()
print(s1)
print(x)
'''
#remove the element
"""
x=s1.remove(10) #it removes the particular element as given 
print(s1)
print(x)
"""

#instersection of element
"""
a1={10,20,30,40}
a2={20,50,60,70}


print(a1.intersection(a2))
print(a1.union(a2))
print(a1.isdisjoint(a2)) # is methods return the values as true or false 
print(a1.symmetric_difference(a2)) #return all uncommon elemnts


"""
#subset and superset

"""
l2=["a","b",10,20,30,20,30,"a"]
s=set(l2) 
print(list(s))
"""
"""
t=(10,20,30,40)
l=list(t)
print(l)
"""


########################.    Boolean    ########################
'''
a=""
print(bool(a))
'''
########################.     None.   ########################

# none is used for initailization

'''
h={}
print(type(h)) '''

########################. dict.  ########################

#.  key:value


########################.Sequence. ########################.
"""
print(list(range(1,1000))) #we need to used list,set or tuple without these set tuple we cannot print the range 

"""

########################.Operator########################.


#bitwise operator
'''
x=3
y=2
x += 2
print(x)
'''

# this is bitwise operator
'''
x &=2
print(x)
'''

'''
x=5
x >>=2.   # here it will be right shift
print(x)

5 ----> 0 1 0 1
   ---> 0 0 1 0
   ---> 0 0 0 1   -->decicaml 001 is 1
   '''
                  
  #when we use left shift it is increasing 
  
# == is check the value (equality operator )
'''
a = 10
b = 20

if (a == b):
    print("hai")
else:
    print("nahi hai")
'''

#membership operator
'''
l=[10,20,30,40,50]

print(300 no in l)'''

"""
a=10
b=20
print(b is a ) #it is going print the false
"""


'''
x=[1,2,3,4]
y=[1,2,3,4]
print(x is y) #is operator is checking the address of the instance '''

######################## Condional statement ########################

'''
- if
- else
- if elif else # ladder
'''


# if else
"""
a=100
b=50
if a>b: # these : define the condition is eneded
    print("a is greteer than b ")
    print("A is evergreen")
else:
    print("To rehendo fir")     """
    
    
# if elif ladder
'''
a=100

if a<50: # these : define the condition is eneded
    print("a is greteer than 50 ")
    print("A is evergreen")
elif a==200:
    print("a is equal to 200")
else:
    print("a is greater than 50")
    
print("I am a boy")
    '''
    
'''
name = input("Enter your name: ") 
age = int(input("Enter Your age: "))
print("Gotya", name,age)
if(age>=18):
    print("U are  elligable for license")
else:
    print("U are not elligable for license")
''' 

# code for the cust bank balance checking and print msg
"""
name =input("Ente the name of customer")
acc= int(input(" Enter the balance of the customer: "))
print("Hello" ,name,acc)
if(acc<=50):
    print("Sir aaaple paise khup kami padat ahe krupaya rashi vadva")
else:
    print("Thankx for being the family of ur bank1")
   
    """
    
    
######################### LOOPS. #########################
'''
for 
while
'''

# for i these i is iterator
# iteration is the process of performing is a single task multiple times 
'''
for i in range(5):
    print(i,end=" ") # in these there is new line print print statement
    '''


#while loop
# it is manully incremneted
'''    
i=0
while(i<10):
    print(i)
    i=i+1    
    '''
    
"""    
1=[1]  # for loop can go into infinte loop
for i in  1:
    1.append(i)
print(1)"""

'''
    l=[10,20,30,40,50]

    for i in l: #if these case if for is completion its iteration then only the else part will be execute else it is not gpoing to 
        print(i)
        if i==30:
            break #these break statement will force fully stop the loop 
    else:
        print("These for loop exits completly")
    
'''

'''
a=[5,3,2,6,8,9,2,5]

print("Even numbers")
for i in a:
    if i%2==0:
        print("The number is even")
    else:
        print("The num is odd")

'''


"""
even=[]
odd=[]

for i in range(1,11):
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
print(even)

print(odd)
"""

#REMOVING THE DUPLICATE NUMBER FROM THE TUPLE
'''
t=(10,20,30,40,30,40,50,40)
l=list(t) #TUPLE IS CONVERTED INTO LIST
o=[]
for i in l:
    if i not in o:
        o.append(i)
        print(o)
    

'''


'''
l=[1,2,3,4,5,6,7,8,9]
for i in l:
   
    if i==5:
        continue
    print(i)
    
'''
   
   
'''
k=[2,5,3,7,9,4,3,2,1,10]

o=[]
for i in k:
    if i not in o:
        o.append(i)
        print(o)
    
    temp=k
'''



    
# while loop with else HW




'''rows=5
for i in range(1,rows+1):
    print("*"*i)
    
    
    
    
    
rows=5
for i in range(2,rows+1):
    print("1"*i)





rows=5
for i in range(1,rows-1):
    print("*"*i)
    
    
    
    
    
    #star pattern matrix
    
    
for i in range(1,6):
    for k in range(1,i+1):
        print("*",end=" ")
print()
         
       
         '''   
         
         
#fun logic
"""         
print(" * "*1)
print(" * "*2)
print(" * "*3)
print(" * "*4)"""




"""
for i in range(5, 0, -1):
    print(" * " * i)
"""



'''
n = 5
for i in range(n):
    print("* " * n)
'''



''''
             *
            **
           ***
          ****
         *****
 '''
 
 
 
'''         
n = 5
for i in range(1, n + 1):
    print(" " * (n - i) + "*" * i)

'''
# its opposite 
'''
n=5
for i in range(1,n-1):
    print(" "* (n-1)+"*"*i)
    
'''


#traingle 
'''
n = 5
for i in range(1, n + 1):
    print(str(i) * i)
'''

# printing the tree in the form of numbers
'''
num = 1
for i in range(1, 5):
    for j in range(i):
        print(num, end=" ")
        num += 1
    print()
'''



#simple logic for table
'''
for i in range(1,11):#we have took lenght from 1 to 11 
    print(f"2x{i}={2*i}")  # after that we have print the f and toook the 2x and took the iteration starting from the 1 and it gets incremented
    
    '''
    
    
#table of 13
'''
for i in range(1,11):
    print(f"13x{i}={13*i}")
    
    
for i in range(1,11):
    print(f"12x{i}={12*i}")
    
    '''
    







################################. Function ###################################


#def --> defincation
'''
def func(a,b,c,d):  #created a function 
    print(a,b,c,d)  #we just print the message
    
func(10,20,30,40)    #we have call the function here
  '''  

'''
def func1(a,b,c,d=100):
    print(a,b,c,d)

func(10,20,30,40)  #call the function with origrinal name
'''


#pass:- the pass is used in python for that limited time after word it can be define it 

#args:- this args is used to define the lenght of the variable

'''
def func(*args):  # this args can be used as a temp variable
    print(args)
    
func(10,20,30,40,50,60,70)
    
'''

'''
def func(a):
    print(a)
    
func(a=10)
'''



# Q] We have to take a input from the user and do the sum of all numbers

'''
def func(a,b,c,d):
    sum=a+b+c+d
    print(sum)
    
a=int(input("Enter number a :"))
b=int(input("Enter number b :"))
c=int(input("Enter number c :"))
d=int(input("Enter number d :"))


x=sum(a,b,c,d)
print(x)
'''



#we have to add the number and take the input form the user 
# imp wala

"""def func():
    sum=0
    for i in range(5):
        val=int(input("Enter the value :"))
        sum=sum+val
        print(sum)
func() 
    """
    





###################. Game #####################

# Stone
# paper
# scissor
 
''' 
import random

user_score=0
com_score=0

l=["stone","paper","scissor"]

for i in range(5):
    user_choice = input("Enter your choice (stone/paper/scissor): ")
    com_choise=random.choice(l)  #computer enters random choise from the list  
    print(com_choise)
    
    if(user_choice==com_choise):  #if both choise are same thenit will be draw
        print("draw")
    elif(user_choice=="paper" and com_choise=="stone"):
        user_score+=10
        print("u won the round :)")
        
    elif(user_choice=="stone" and com_choise=="scissor"):
        user_score+=10
        print("u won the round :)") 
        
    elif(user_choice=="scissor" and com_choise=="paper  "):
        user_score+=10
        print("u won the round :)")   
    else:
        com_score+=10
        print("computer wins this round")    
        
        
        print("This is the end of the code\n")
    
    if user_score>50:
        print("user is winner :)")
    elif com_score>50:
        print("computer is winner")
    else:
        print("The match is draw")


print("cong you have completed the game")
 '''
 
 
 
 
 
 
 
 
 
 
 
 


#####################scope of variable##################### 

'''
x=10  #global variable

def func1(func):
    print("this is a function :") 
    
    global x  
    #func()
    z=100
    x=x+10  #local variable
     print(f"adter updating x is {x}")

    print(f"This is the value of x inside the function {x}")
    
    '''
    



    
''' 
    def wrapper_function():
        print("this is wrapper function :")
        func()
        
    wrapper_function() # we have to call both function to get the output
    
def func2():
    print("this is another function :")

func1(func2) # func2 is passed as an argument to function


'''































    




'''
# MATCH CASE OR SWITCH CASE

a=int(input("Enter the number from 1 to 5 :"))
match a:
    case 1:
        print("One")
    case 2:
        print("Two")
    case 3:
        print("Three")
    case 4:
        print("four")
    case 5:
        print("five")
    case __:
        print("ja bhokat")    
            
    '''
    
'''
x=10 #global variable 
def func():
    global x
    z=100
    print(f"Value of x inside the function :{x}")
    x=x+10
    print(f"after updating x inside the function :{x}")
    print(f"Value of z inside the function :{z}")
func()
'''

'''
x=10 #global variable
def func():
    global x
    x=100
    print(x) # this will call the nearrest varibale though it is global
  
func()

#output :100
'''



"""
x=10 #global variable
def func():
    global x
    z=100  #local variable to func but it is non local to wrapper_function
    def wrapper_function():
        #print(z)
        z=x+100
        print(z)
    print(x) # this will call the nearrest varibale though it is global
    wrapper_function()
func()"""




'''
def fun1():
    def wrapper_func():
        print("this is wrapper function :")
        
    
        def inner_func():
            print("this is inner function :")

        return inner_func
add=wrapper_func()
print(add)
    return wrapper_func #we have not call the fnuction here we have just return the function

addr=fun1()
print(addr)
addr()'''







##############################. Exception handling ##############################

'''
try:
    a=int(input("Enter the number a :"))
    b=int(input("Enter the number b :"))
    c=a/b
    print(c)
except ZeroDivisionError:
    print("b cannot be zero")
except ValueError:
    print("Invalid input please enter the valid number")
except Exception as e:
    print("An error occurred:", e)
finally:
    print("Execution completed.")
    
 ----->   #except:
        print("An unexpected error occurred.")
        
        
 ----->   else block is executed when there is no exception
 
 ----->try block is used to test a block of code for errors
 
 ----->finally block is used to execute a block of code regardless of whether an exception occurred or not
'''



a=10
b=20
try:
    print(a/b)
except NameError as e :
    print("this error to be removed please define the variable",e)
else:
    print("No error found")
finally:
    print("Execution completed")
    
    
    
    
    
    
    
'''    
a = 10
b = 20

try:
    # Since 'a' and 'b' are defined above, this will run fine
    print("A") 
except NameError as e:
    # This only runs if you try to use a variable that hasn't been defined
    print("This is a name error, please define the variable:", e)
else:
    # This runs ONLY if no error occurred in the try block
    print("No error found")
finally:
    # This runs every single time
    print("Execution completed")
    '''
    
    
#add of two number input form user input should be without typecasting and check the input it string or interger it is integer convert into string and vice versa if it is string convert into integer and do the addition of two number
def add_num():
    try:
        a = input("Enter the first number: ")
        b = input("Enter the second number: ")
        
        # Calculate the sum
        total = int(a) + int(b)
        print("The sum of two numbers is:", total)

    except ValueError:
        # This catches cases where input is text instead of numbers
        print("Invalid input! Please enter proper numbers.")
        
    finally:
        # This always runs no matter what
        print("This is the finally block.")

# Don't forget to call the function
add_num()

'''            
a=input("Enter the first number :")
b=input("Enter the second number :")

try:
    a=int(a)
    b=int(b)
    sum=a+b
except: Value as e:
    print(e)
    print("Invalid input please enter the proper number")'''
    




#################### oops ##########################


class student:
    pass
s1=student()


#diff of function and method

# ca;ss method and instance  method

class Employee ():
    name="lokesh"
    
    def __init__(self,age,name):
        self.age=age
        self.name=name
        
obj=Employee()
print(obj.name)