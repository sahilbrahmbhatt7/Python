
# 1.# name and 4 subject total marks and percentage

name=input("enter your name:-")
subject1=int(input("enter dsa marks"))
subject2=int(input("enter ooad marks"))
subject3=int(input("enter py marks"))
subject4=int(input("enter dad marks"))

total=subject1+subject2+subject3+subject4
percentage=total/400*100

print(f"your name is a {name} and your total marks is a {total} and percentage is a {percentage}%")

# 2

# write a py program that  collection multiple types of a data (e.g..name,age,height,and student status) from the user input ,stores them in a dict ,and then print out the collection data 
# dict
user_dict={}

user_dict["name"]=input("enter your name:-")

user_dict["age"]=int(input("enter your age:-"))

user_dict["height"]=float(input("enter your height:-"))

user_dict["student"]=(input("are you student(yes/no):-"))

print(user_dict)
