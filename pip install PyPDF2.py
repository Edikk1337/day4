import pip install PyPDF2

from PyPDF2 import PdfReader

# Enter PDF file name
file_name = input("Enter PDF file name: ")

# Open PDF
reader = PdfReader(file_name)

# Count pages
pages = len(reader.pages)

# Print result
print(f"The PDF contains {pages} pages.")