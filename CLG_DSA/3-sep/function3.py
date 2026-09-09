'''
#WAP menu driven using function makeing the calculator

def fun(a,b):
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    choise=int(input("Enter the number :"))
    if choise==1:
        print("Addition is :",a+b)
    elif choise==2:
        print("Subtraction is :",a-b)
    elif choise==3:
        print("Division is :",a/b)
    elif choise==4:
        print("Multiplication is :",a*b)
    else:
        print("Invalid Choise")

a=int(input("Enter the number for a:"))
b=int(input("Enter the number for b:"))
fun(a,b)'''


def stud():
    print("1.create stud id")
    print("2.read stud id")
    print("3.delete stud id")
    print("4.update stud id")
    
stud=input("Enter your choice:")
if choise==1:
    print("create stud id")
elif choise==2:
    print("read stud id")
elif choise==3:
    print("delete stud id")
elif choise==4:
    print("update stud id")

stud()

# find the live use case of menu driven programming in insdustry within 5min