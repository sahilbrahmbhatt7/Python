# q.1  simple  program to determine if a given  year is a leap year using user input.


# a leap year is a if is divisible by 4 ,,,but not if is is a  divisible by 100 and 400 ..


year=int(input("enter your leap year..."))
if (year %4==0 and year %100 !=0)or (year%400==0):
    print(f"{year} is a leap year :")
else:
      print(f"{year} is not a leap year :")


# q=2: login authentication using condition statement .
 # assume you have  a predefined username and password

 # both username and password are correct..
 # username is correct but password is incorrect..
 # username is incorrect..

predefined_usename="sahil"
predefined_password="sahil1302"

username=input("enter yout username:=")
password=input("enter your password:=")

if username==predefined_usename:
	if password==predefined_password:
		print("login successful")
	else:
		print("incorrect password")

else:
	print("invalid username")

# q.3 admission eligible :a university has following admisssion:
# marks in mathematic>=65
# marks in physics>=55
# marks in chemistry>=50
# total marks in all subject >=180 or total marks in mathematic and physics>=140

# write a program that taken marks in three subject as input and print|
#  whether the subject is eligible for admission

mathematic_marks=int(input("enter your mathematic marks:="))
physics_marks=int(input("enter your phusics marks:="))
chemistry_marks=int(input("enter your chemistry marks:="))

# total_marks=mathematic_marks+physics_marks+chemistry_marks

if (mathematic_marks>65 and physics_marks>=55 and chemistry_marks>=50 and (mathematic_marks + physics_marks + chemistry_marks) >=180) or (mathematic_marks+physics_marks)>=140:

	print("you are a eligible..")
else:
	print("you are not eligible")
