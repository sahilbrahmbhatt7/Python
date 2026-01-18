student=[]
def add_student():

	name=input("enter your name:")
	rollno=int(input("enter your rollno"))
	markspy=int(input("enter python marks"))
	marksdad=int(input("enter dad marks"))
	marksdsa=int(input("enter dsa marks"))
	marks={"py":markspy,"dad":marksdad,"dsa":marksdsa}

	student.append({"name":name,"rollno":rollno,"marks":marks})



def display():

	print(student)

def search():
	flag=0
	no=input("enter rollno to search")

	for cntr in student:

		if cntr["rollno"]==no:
			print(cntr["name"])

			flag=1
			break
	if flag==0:

		print("data not found")

def result():
	total=marks["py"]+marks["dad"]+marks["dsa"]

while True:
	print("1.add student")
	print("2.display student")
	print("3.search")
	print("4.result")
	print("5.exit")

	choice=int(input("enter a choice:"))
	if(choice==1):
		add_student()
	elif(choice==2):
		display()
	elif(choice==3):
		print("searching")
		search()
	elif(choice==4):
		result()
	else:
		print("exit")
		exit()

