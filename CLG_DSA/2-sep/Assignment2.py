#Take two numbers and an operator (+, -, *, /) from the user. Use match-case to perform the calculation.

a=int(input("Enter the first number :"))    #took the input from the user for first number
b=int(input("Enter the second number :"))   #took the input for the user
opertor=input("Enter the operator:")   #took the input for the user for operator

match opertor:
    case"+":
        print("Addition",a+b)
    case"-":
        print("Subtraction",a-b)
    case"*":
        print("Multiplication",a*b)
    case"/":
        print("Division",a/b)
    case _:
        print("Invalid operator")