'''3. Number Checker
Take a number from the user and check whether it is:
Positive
Negative
Zero
If it is positive, additionally check whether it is even or odd.'''


a=int(input("Enter a number:"))    #took the input from the user for first number
if a>0:
    print("The number is positive:")
    if a%2==0:
        print("The number is even ")
    else:
        print("The number is odd ")
elif a<0:
    print("The numbe is negative")
else:
    print("The number is zero")