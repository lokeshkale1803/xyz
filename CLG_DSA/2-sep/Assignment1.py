# Take the student's name and marks as input. Display the name and determine the grade using if-elif-else.

name=input("Enter hte student name:") #took the input from the user and stored it in a variable name
a=int(input("Enter the marks:")) #took the input from the user and stored


if a==100:
    print("U are Topper of the school")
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