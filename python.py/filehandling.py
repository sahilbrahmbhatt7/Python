# what is file handling
# open and read file
# write and append file
# create file
# close file
# work on txt,csv,excel,pdf file



# file handling:- it is a aloows you to read from and write to files.

# this is a important when you want to store data permenetly or work with large databases..

# steps:
# 		opening file
# 		reading file
# 		writing file
# 		closing file

# 1.open file

the perform the operations (read/write) on a file,you first need to open the file using py open()function

file_object=open("file_name","model")

file_name:-name of the file(can be a relative)

mode:-(read,write,append,etc..)
 
 ex: == file=open("example.txt","r")