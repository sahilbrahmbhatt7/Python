# condition statement in py
 # types
 # example

# it is a allows you to execute  code  based on  condition evaluation to true of false.

a=26
b=108
if b>a:
	print("b is a greater")

# types:
# 1. if 
# 2. if-else
# 3. if-elif-else
# 4.  nested  if else
# 5. condition expression (ternary operators)

# 1.# if conditions: used to test a conditions and executes a block of code only if  the condition true

age=25

if age>20:
	print("you are a adult")

# 2.if else:= it is a provide a alternative block of a code to execute if  the  condition false.

temp=30
if temp>25:
	print("it s hot day..")
else:
	print("it s cool day")
 
# 3. if elif else := it is a  allows to check multiple conditions and execute diffrent blocks of code 
#    based on which conditions is true..


score=int(input("enter your marks:="))

if score>=90:
	print("grade:- A")
elif score>=80:
	print("grade:-B")
elif score>=70:
	print("grade:=C")
else:
	print("grade:=D")

# 4. nested if else := if else statement inside the another if else statement.


number=int(input("enter your number:="))

if number>0:
	if number % 2==0:
		print("the number is a positive and even..")
	else:
		print("thw number is a positive and odd..")

else:
	if number==0:
		print("the number is a zero..")
	else:
		print("the number is negative")


# 5.  condition expressions := it is a shorthand way to write simple if else statement. also known as a 
		# ternary operators

age=26

status="major" if age>=18 else "minor" 
print(status)


value=None

if value:
	print("value is True")
else:
	print("value is False")


# write a simple program to determine if a given year is a  leap year using user..



year=int(input("enter your leap year..."))
if  year % 4 == 0 :
    print(f"{year} is a leap year :")
else:
      print(f"{year} is not a leap year :")