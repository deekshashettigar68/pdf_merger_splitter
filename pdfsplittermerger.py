from PyPDF2 import PdfMerger, PdfReader, PdfWriter
print("Hello user!!!")
print(" Enter the task :")
print( " 1. Merge the pdf")
print( " 2. Split  the pdf")
print( " 3.  delete a page from the pdf")
print( " 4. Exit")
a = int(input("Enter your choice:"))
match a :
   case 1:
        merger = PdfMerger()
        n = int(input("Enter the number of files to merge :"))
        pdfs=[]
        for i in range(0,n):
            name =input(f"Enter the {i+1}. pdf :")
            pdfs.append(name)
    
        for pdf in pdfs:
            merger.append(pdf)

        merger.write("merged-pdf.pdf")
        merger.close()
   case 2:
        reader = PdfReader(input("Enter PDF file to split: "))
        writer = PdfWriter()

        start = int(input("Enter start page: "))
        end = int(input("Enter end page: "))

        for i in range(start-1, end):
            writer.add_page(reader.pages[i])

        output = input("Enter output file name: ")
        
        with open(output, "wb") as f:
            writer.write(f)

        print("PDF split successfully!")