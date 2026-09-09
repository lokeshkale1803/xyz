'''a=int(input("Ente the number:"))
match a:
    case 1:
        print("One")
    case 2:
        print("Two")    
    case 3:
        print("Three")
    '''


'''a=int(input("Enter the number:"))
b=int(input("Enter the number:"))

operator=input("Enter the operator: ")

match operator:
    case "+":
        print("Addition",a+b)           
    case "-":
        print("Subtraction",a-b)
    case "*":
        print("Multiplication",a*b)         
    case "/":
        print("Division",a/b)
    case _:
        print("Invalid operator")'''
        
      
      
      
      
      
      
        
   '''     
def func(a, b, operator):

    match operator:
        case "+":
            print("Addition", a + b)

        case "-":
            print("Subtraction", a - b)

        case "*":
            print("Multiplication", a * b)

        case "/":
            print("Division", a / b)

        case _:
            print("Invalid operator")


a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
operator = input("Enter operator: ")

func(a, b, operator)

'''




a=int(input("Enter the number:"))
b=int(input("Enter the number:"))
operator=input("Enter the operator: ")
match operator:
    case "+":
        print("Addition",a+b)
    case "-":
        print("Subtraction",a-b)       
    case "*":
        print("Multiplication",a*b)
    case "/":
        print("Division",a/b)
    case _:
        print("Invalid operator")