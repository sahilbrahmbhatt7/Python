
students=[]
index=0
print(index)


def addstudent():
	contact=[]
	global index

name=input("enter your name:")
rollno=int(input("enter your rollno:"))

while(True):
	contact.append([int(input("enter your contact no:"))])
	choice=input("enter 1 to add another/1")
	if(choice=="1"):
		continue
	else:
		break



marksoad=int(input("enter your oad marks:"))
markscs=int(input("enter your cs marks:"))
marksdsa=int(input("enter your dsa marks:"))

marks={"oad":marksoad,"cs":markscs,"dsa":marksdsa}

student.append({"name":name,"rollno":rollno,"contact":contact,"marks":marks})

index=index+1

def displaystudents():
	for val in students:
		print(val)

