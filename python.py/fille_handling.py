# file handling


# mode:  r-read  ,  w-write  ,  a-append

#open file

file=open("example.txt","r")

# read file
file=open("example.txt","r")
content=file.read()  #read entire data
print(content)
file.close() #best practice



file=open("example.txt","r")
content=file.readline()  #read first line data
print(content)
file.close() #best practice



file=open("example.txt","r")
content=file.readlines()  #read list entire data
print(content)
file.close() #best practice



# write to a file

file=open("example1.txt","w")  #write  mode
file.write("namaste..!!")
file.close()


file=open("example1.txt","a") #append mode
file.write("\n acha hua...")
file.close()
