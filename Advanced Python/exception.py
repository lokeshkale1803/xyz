'''while true:
    try:
        x = int(input("Enter a number: "))
        y = 10 / x
    except ValueError:
        print("That's not a valid number. Please try again.")
    except ZeroDivisionError:
        print("You can't divide by zero. Please try again.")
    else:
        print(f"10 divided by {x} is {y}")
        break
    finally:
        print("Execution of the try-except block is complete.")
        
        '''
        
        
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
    
    
a=10
b=20
try:
    print("A")
expect nameerror as e :
    print("This is a name error please define the variable",e)
else:
    print("no error found")
finally:
    print( "Execution completed")
    
a=10'''






while True:
    try:
        a=int(input("Enter the first number :"))
        b=int(input("Enter the second number :"))
        print(a+b)
    
        
    except ZeroDivisionError:
        print("You can't divide by zero. Please try again.")