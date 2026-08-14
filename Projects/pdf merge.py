# we have search in browser for pdf2 package 
# after that we have installeed the pip install PyPdf2


from PyPDF2 import PdfWriter #this is library

merger = PdfWriter()

pdfs = []
n = int(input("How many pdfs do you want to merge?\n"))
# This is a nice way to iterate using for loops in Python 
for i in range(0, n): 
    name = input(f"Enter the name of pdf {i + 1}: ")
    pdfs.append(name)

for pdf in pdfs:
    merger.append(pdf)

merger.write("merged-pdf.pdf")
merger.close()