'''Student Grade calculator
Take marks from the user and print the grade:
90–100 → A+
75–89 → A
60–74 → B
40–59 → C
Below 40 → Fail
Also check whether marks are valid.'''

a = int(input("Enter your marks: "))

if a < 0 or a > 100:
    print("Invalid marks")
elif a <= 90 and a >= 100:
    print("A+")
elif a >= 75:
    print("A")
elif a >= 60:
    print("B")
elif a >= 40:
    print("C")
else:
    print("Fail")