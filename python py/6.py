# liststu = []

# while True:
#     print("\n----- MENU -----")
#     print("1. Add")
#     print("2. create dict")
#     print("3.search data")
#     print("4.exit")
    
#     choice = int(input("Enter your choice: "))

#     if choice==1:
#         print("add students")
#         # 1.input data
#         name=input("enter your name:")
#         no=int(input("enter your no:"))
#         marks=int(input("enter your marks:"))
#         # 2. creat dict 
#         dictstu={"name":name,"no":no,"pythonmarks":marks}
#         # 3.add dict to list

#         liststu.append(dictstu)

#     elif choice==2:
#         print(liststu)
#         print("print data")
#     elif choice==3:
#         print("search data")

#         for singlestu in liststu:

#             if singlestu["no"]=="10":

#                 print(singlestu ["name"])
#                 print(singlestu ["pythonmarks"])
#                 print(singlestu ["no"])

#                 print("__")
                

#             else:
#                 print("not found")
#     else:
#         print("exit")
#         exit()


students  =[]
def add_stu():
    name = input("Name:enter your name ")
    age = int(input("Age: enter your age "))
    m1 = float(input("Marks 1: enter dsa marks "))
    m2 = float(input("Marks 2: enter ooad marks"))
    m3 = float(input("Marks 3: enter python marks"))
    
    students.append({'name':name,'age':age,'marks':[m1,m2,m3]})
    print(students)  # optional

add_stu()