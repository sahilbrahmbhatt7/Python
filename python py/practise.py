# # # # # Q1. Input 3 numbers, print largest

# # # a=int(input("enter number:"))
# # # b=int(input("enter number:"))
# # # c=int(input("enter number:"))

# # # if a>b and a>c:
# # # 	print(f"largest number is a={a}")
# # # elif b>a and b>c:
# # # 	print(f"largest number is b={b}")
# # # else:
# # # 	print(f"largest number is c={c}")


# # # # Q2. Print numbers 1 to N but skip multiples of 3


# # # n=int(input("number"))

# # # for i in range(1,n+1):
# # # 	if i %3==0:
# # # 		continue
# # # 	print(i)

# # # Q3. Check if a string is palindrome


# # # s=input("name :-")

# # # if s==s[::-1]:
# # # 	print("palindrome")
# # # else:
# # # 	print("not palindrome")

# # # Q4. Sum of all even numbers in a list

# # list=[1,2,3,4,5,6,7]
# # total=0

# # for i in list:
# # 	if i %2==0:
# # 		total+=i
# # print(total)


# # # Q5. Count frequency of each character in a string

# # s = "hello"
# # freq = {}
# # for ch in s:
# #     if ch in freq:
# #         freq[ch] += 1
# #     else:
# #         freq[ch] = 1

# # for k,v in freq.items():
# #     print(k, ":", v)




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

	# sutdents.update({index:{
	# 		"name":name,
	# 		"rollno":rollNo,
	# 		"contect":contect,
	# 		"marks":marks
	# 		}})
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

# print("""
# 1 Add Student
# 2 Display
# 3 Marks of One Student
# 	""")
# while(True):
# 	choice=input("Enter choice : ")
# 	if choice=="1":
# 		addstudent()
# 	elif choice=="2":
# 		displayStudents()
# 	elif choice=="3":
# 		markSheetOfOneStud()
# 	elif choice=="4":
# 		break
# 	else:
# 		print("Invalid Input")