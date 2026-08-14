print("Hello world!")








#for loop

# this for loop is auto incremented we have to not increment it manually

for i in range(5):   #for loop from 0 to 4
    print(i)
    
#other
'''
for i in range(1,11):         #we have took the range starting
    form 1 to 10
    print(f"2x{i}={2*i}")       # simple logic for the multiplication table of 2
    '''





# while loop in the python

i=1
while i<=5:          #while loop from 1 to 5
    print(i)
    i+=1
    
    
    



# FUNCTION IN PYTHON

def func(a,b,c,d):   #defining a function
    print(a+b+c+d)
    
func(1,2,3,4)  #calling the function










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
        
        
        
        
        
        
        
        
        
        
        
# Pass continue and break statement in python


# the pass statement is used to fill the code when we dont want to write anything in that block
# the continue statement is used to skip the current iteration and move to the next iteration
# the break statement is used to exit the loop when a certain condition is met

for i in range(1,6):
        if i==3:
            pass
        print(i)
            
    
    
    


"""
#loop in the python


if True:
    pass  # using pass statement in the if block
else:
    print("False")
    """
    
    
a=int(int("Enter a number :"))

match num:
    case 1:
        print("monday")
    case 2:
        print("tuesday")
    case 3:
        print("wednesday")
    case 4:
        print("thursday")
    case 5:
        print("friday")
    case 6:
        
        print("saturday")