#creating files
with open("ex_doc.txt","w") as data:
    data.write("This is the content of ex_doc.txt:\n")
    data.write("This is the second line.\n")
    data.write("This is the third line.\n")
    data.write("This is the fourth line.")
    print("'ex_doc.txt' created successfully with content.")
with open("Sample_doc.txt","w") as data:
    data.write("This is the content of 'Sample.txt':\n")
    data.write("This is the second line.\n")
    data.write("This is the third line.\n")
    data.write("This is the fourth line.")
    print("'Sample_doc.txt' created successfully with content.")
#reading file
with open("ex_doc.txt","r") as data:
    print(data.read())
#spliting into words
with open("ex_doc.txt","r") as data1:
    data2=data1.readlines()
    print("words in the file 'ex_doc.txt' are:\n")
    for line in data2:
        word=line.split()
        print(word)
    data1.close()
#checking if file exists
import os
print("Checking if 'My_File' exists or not....")
if os.path.exists("My_File.txt"):
  os.remove("My_File.txt")
if os.path.exists("My_File.txt"):
    print("'My_File' exists!!")
else:
  print("The file 'My_File.txt' does not exist..")
  #creating the file if it doesn't exist 
my_file = open("My_File.txt", "w")
my_file.write("This is the content of My_File.txt:\n")
my_file.write("This is the second line.\n")
my_file.write("This is the third line.\n")
my_file.write("This is the fourth line.")
my_file.close()
print("'My_File' created successfully with content...")
#removing a file
if os.path.exists("Sample_doc.txt"):
    os.remove("Sample_doc.txt")
    print("file 'Sample_doc.txt' file has been removed..")



