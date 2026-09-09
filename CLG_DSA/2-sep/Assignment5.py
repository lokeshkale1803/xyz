'''5. Electricity Bill
Take the number of units consumed and calculate the bill:
0–100 units → ₹5/unit
101–200 units → ₹7/unit
Above 200 units → ₹10/unit
Also check whether the entered units are valid.'''

a=int(input("Enter the number of units consumed:"))    #took the input from the user for first number
if a<0:
    print("Invalid units")
elif a<=100:
    print("The bill amount is:",a*5)
elif a>100 and a<=200:
    print("The bill amount is:",a*7)
elif a>200:
    print("The bill amount is :",a*10)
else:
    print("invalid")
    

