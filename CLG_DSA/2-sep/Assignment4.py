'''4. ATM Menu
Take the user's current balance and display a menu:
1. Check Balance
2. Deposit
3. Withdraw
4. Exit
Use match-case for the menu and if-else to validate the withdrawal amount.'''


a=int(input("Enter your current balance:"))    #took the input from the user for first number
print("1. Check Balance")
print("2. Deposit")
print("3. Withdraw")
print("4. Exit")
menu=int(input("Enter your choice:"))   #took the input for the user for menu

match menu:
    case 1:
        print("Your current balance is:",a)
    case 2:
        deposit=int(input("Enter the amount to deposit:"))
        a+=deposit
        print("Your new balance is:",a)
    case 3:
        withdraw=int(input("Enter the amount to withdraw:"))
        if withdraw>a:
            print("Insufficient balance")
        else:
            a-=withdraw
            print("Your new balance is:",a)
    case 4:
        print("Thank you for using our ATM. Goodbye!")
    case _:
        print("Invalid choice")