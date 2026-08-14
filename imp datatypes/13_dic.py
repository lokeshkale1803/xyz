#dictonary in python
#Dictonary is mutable datatype in python
#Dictonary is defined by curly brackets {}
#Dictonary stores data in key-value pairs



student={"lokesh":18,"ram":19,"shyam":30} # the : is used to separate key and value
print(student,type(student))

print(student.keys())

student.pop('ram') # it will remove the key-value pair from the dictonary
print(student)