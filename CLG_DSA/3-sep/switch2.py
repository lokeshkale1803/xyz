'''Write a Python program using match-case that takes a number from 1 to 7 and prints the corresponding day of the week.

Example:

Input: 3
Output: Wednesday

Requirements:

Use match-case

Use case _ for invalid input

Take the number using input()'''


a = int(input("Enter a number from 1 to 7: "))

match a:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thrusday")
    case 5:
        print("Friday")
    case 6:
        print("Satuday")
    case 7:
        print("Sunday")
    case _:
        print("Invalid")