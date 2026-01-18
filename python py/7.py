students=[]

# add students
def add_stu():
	name=input("enter your name:")
	age=int(input("enter your age:"))
	m1=float(input("enter your dsa marks:"))
	m2=float(input("enter your ooad marks:"))
	m3=float(input("enter your py marks:"))

	students.append({"name":name,"age":age,"marks":[m1,m2,m3]})

	print("student added successfully" )
   
# 	print(students)

# add_stu()

# display students

def dis_stu():
    if not students:
        print(" No records found.\n")
        return
    print("\n--- Student Records ---")
    for s in students:
        print(f"Name: {s['name']}, Age: {s['age']}, Marks: {s['marks']}")
#         print(students)

# dis_stu()	

# search students
def search_stu():
	n=input("enter name to search:")
	for s in students:
		if s["name"].lower()==n.lower():
			 print(f"Name: {s['name']}, Age: {s['age']}, Marks: {s['marks']}")
			 return
	print("student not found")
# 	print(students)

# search_stu()

# update

def update_stu():
	n=input("enter name to update marks:")
	for s in students:
		if s["name"].lower()==n.lower():
			s["marks"][0]=float(input("enter new marks 1:"))
			s["marks"][1]=float(input("enter  new marks 2:"))
			s["marks"][2]=float(input("enter new marks 3:"))
			print("marks updated\n")
			return
	print("student not found\n")
# 	print(students)
# update_stu()


# delete

def del_stu():
	n=input("enter delete name:")
	for s in students:
		if s["name"].lower()==n.lower():
			print("removed name\n")
			return
	print("student not found\n")

# del_stu()

# highest marks

def high_stu():
    if not students:
        print(" No records found.\n")
        return
    high = max(sum(s['marks']) for s in students)
    for s in students:
        if sum(s['marks']) == high:
            print(f" Topper: {s['name']} → Total = {high}\n")

#     print(students)

# high_stu()

while True:
    print("""
==== Student Management Menu ====
1. Add Student
2. Display Students
3. Search Student
4. Update Marks
5. Delete Student
6. Highest Marks
7. Lowest Marks
8. Average Marks
9. Total Students
10. Pass Percentage
11. Exit
""")

    ch = input("Enter your choice: ")

    if ch == '1':
        add_stu()
    elif ch == '2':
        dis_stu()
    elif ch == '3':
        search_stu()
    elif ch == '4':
        update_stu()
    elif ch == '5':
        del_stu()
    elif ch == '6':
        high_stu()

    else:
        print(" Invalid choice! Try again.\n")
