what is file handling
open and read file
write and append file
create file
close file
work on txt,csv,excel,pdf file



file handling:- it is a aloows you to read from and write to files.

this is a important when you want to store data permenetly or work with large databases..

steps:
		opening file
		reading file
		writing file
		closing file

1.open file

the perform the operations (read/write) on a file,you first need to open the file using py open()function

file_object=open("file_name","model")

file_name:-name of the file(can be a relative)

mode:-(read,write,append,etc..)
 
 ex: == file=open("example.txt","r")


 2.read from a file:-once a file open ,you can read from it using method:-
 	1.read():-read the entire content of the file.
 	2.readline():-read one line from the file at a time.
 	3.readlines():-read all lines into a list.

 	1.reading entire file:-

 							file=open("example.txt","r")
 							content=file.read()
 							print(content)
 							file.close()

 	2.reading one line at a time:-
 							file=open("example.txt","r")
 							line=file.readline()
 							print(line)
 							file.close()

3. write file:- to write file, you can use the write() or writelines () method:-
																				
																				1.write():-write a string to the file..

																				2.writelines():-write a list of string.

	1.writing a file:-

						file=open("example.txt","w")
						file.write("hello,world!")
						file.close()


	2.add line to the end:-

							file=open("example.txt","a")
							file.write("\n this is  an  append line..")
							file.close()



3.close file:-	

				file.close()