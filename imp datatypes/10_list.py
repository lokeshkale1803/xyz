#List is mutable datatype in python
# The list is defined by square brackets []
# list can store multiple items in a single variable









'''mixed=type[12,"lokesh",12.01,False]
marks=[23,45,67,89]
print(mixed)
print(marks[1:3]) # this slicing the string or interfering the lsit
'''



#######################. append() method in list ##########################
'''marks=[1,2,3,4,5]

marks.append(4)
print(marks) # it will add the element at the end of the list   
'''
 
 
 #####################. pop() method in list ##########################
''' 
marks=[1,2,3,4,5]
marks.pop(2)  
print(marks) # it will remove the element at the given index from the list'''


##################### . insert() method in list ##########################

'''
marks=[1,2,3,4,5]
marks.insert(6,10) #6 is index and 10 is value
print(marks) # it will insert the element at the given index from the list'''


##################### . remove() method in list ##########################
'''
marks=[1,2,3,4,5]
marks.remove(3)
print(marks)

'''



#list common methods
"""
-append
-insert
-remove
-pop
-extend
"""


###################### extendd() method in list ##########################
"""
marks=[1,2,3,4,5]
extra_marks=[6,7,8,9,10]

marks.extend(extra_marks)
print(marks) # it will add the elements of extra_marks list to marks list 


"""


'''
a=5
table=[]
for i in range(1,11):
    table.append(5*i)
print(table)'''




table=[5*i for i in range(1,11)]
print(table)


