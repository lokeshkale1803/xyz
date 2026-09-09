# for function exercise we have recived the one code in google classroom we haev to execute that code and we haev to frame a question for that solution along with the requiremnet and task

# WAP for for temperature in celsis and fahraenheit with choise and get the input 
# from the user and convert it to the other unit and print the result


                # menu driven program for temperature conversion
                
                
def celsius_to_fahrenheit(c):
    return (c * 9 / 5) + 32


def fahrenheit_to_celsius(f):
    return (f-32) * 5 / 9


while True:
    print("\n-- Temperature Converter --")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        c = float(input("Enter Celsius: "))
        print("Fahrenheit:", celsius_to_fahrenheit(c))

    elif choice == 2:
        f = float(input("Enter Fahrenheit: "))
        print("Celsius:", fahrenheit_to_celsius(f))

    elif choice == 3:
        print("Exiting...")
        break

    else:
        print("Invalid choice")
        
celsius_to_fahrenheit(c)