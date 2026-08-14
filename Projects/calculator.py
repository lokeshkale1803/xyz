try:
    a=int(input("Enter the first number: "))
    b=int(input("Enter the second number :"))
    print("what kind of operation do you want to perform .Press + for addition \nPress -for substraction \nPress / for division\nPress * for multiplicatio")
    o=input("Enter the opeation :")
    match o:
        case"+":
            print(f"The result is :{a+b} ")
        case"-":
            print(f"The result is :{a-b} ")
        case"/":
            print(f"The result is :{a/b} ")
        case"*":
            print(f"The result is :{a*b} ")
        case default :
            print("There was an Error :")
        
except Exception as e:
    print("Enter the valid value of a and b")
