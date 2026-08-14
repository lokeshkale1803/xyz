# Operator Overloading in Python is a powerful feature that allows developers to define custom behavior for standard operators (like +, -, *, etc.) when they are used with user-defined classes. This is achieved by defining special methods in the class that correspond to the operators.

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # This special method handles the "+" sign
    def __add__(self, other):
        new_x = self.x + other.x
        new_y = self.y + other.y
        return Point(new_x, new_y)

    # This tells Python how to print the object
    def __str__(self):
        return f"Point({self.x}, {self.y})"

p1 = Point(2, 3)
p2 = Point(4, 5)

# Now you can use the + operator!
p3 = p1 + p2 

print(p3)  # Output: Point(6, 8)
        