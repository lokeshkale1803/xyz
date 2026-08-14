# file operations: read, write, append

# opening a file
file = open("sample.txt", "w")  # open file in write mode
file.write("Hello, World!\n")  # write to file
file.write("This is a sample file.\n")
file.close()  # close the file



#example of append

file = open("sample.txt", "a")  # open file in append mode
file.write("Appending a new line.\n")  # append to file
file.close()  # close the file
# example of read







try:
    file = open("my_file.txt", "r")  # Open in read mode
    content = file.read()  # Read the entire file content
    print(content)
    file.close()  # Close the file
except FileNotFoundError:
    print("File not found.")
 
 
# Reading line by line
try:
    file = open("my_file.txt", "r")
    for line in file: # Efficient for large files
        print(line.strip()) # Remove newline characters
    file.close()
except FileNotFoundError:
    print("File not found.")
 