#tuples are immutable sequences, typically used to store collections of heterogeneous data.
# tuple can store multiple items in a single variable
# tuple is immutable i.e we cant change the value of tuple once it is created
# tuple can be defined using parentheses ()


'''
marks=(1,2,3,4,5)
print(marks) # it will print the tuple
print(marks[1:3]) # this slicing the string or interfering the tuple
marks[3]=10 # it will give error because tuple is immutable'''



#######################. count() method in tuple ##########################

t=(1,2,3,4,5,1,2,1,1)
print(t.count(1))
print(t.count(4))
# it will count the number of occurrences of the given element in the tuple



#######################. index() method in tuple ##########################

t=(1,2,3,4,5,1,2,1,1)
print(t.index(3))
# it will return the index of the first occurrence of the given element in the tuple
print(t.index(1))
