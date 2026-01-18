# """
# Name:string
# RollNo:int
# Contect:[]
# Marks:{3}
# """


sutdents = []
index=0
print(index)

def addstudent():
	contect=[]
	global index

	name=input("Enter name : ")
	rollNo=int(input("Enter RollNo : "))
	
	while(True):
		contect.append(int(input("Enter MoNo : ")))

		choice= input("Enter 1 to add another\n")
		if(choice=="1"):
			continue
		else:
			break

	mrkOAD= int(input("Enter Marks of OAD : "))
	mrkPY= int(input("Enter Marks of PY : "))
	mrkDSA= int(input("Enter Marks of DSA : "))

	marks={"OAD":mrkOAD,"DSA":mrkDSA,"PY":mrkPY}

	
	sutdents.append({
			"name":name,
	 		"rollno":rollNo,
	 		"contect":contect,
	 		"marks":marks
	 		})
	index=index+1

def displayStudents():
	for val in sutdents:
		print(val)

def markSheetOfOneStud():
	roll=int(input("Enter Roll No : "))

	for stud in sutdents:
		if(stud["rollno"]==roll):
			print(stud)
			break

print("""
1 Add Student
2 Display
3 Marks of One Student
4.exit
	""")
while(True):
	choice=input("Enter choice : ")
	if choice=="1":
		addstudent()
	elif choice=="2":
		displayStudents()
	elif choice=="3":
		markSheetOfOneStud()
	elif choice=="4":
		break
	else:
		print("Invalid Input")






# login 


username = input("Enter username: ").strip()
password = input("Enter password: ").strip()

if username == "admin" and password == "1234":
    print("Login successful")
else:
    print("Invalid credentials")
