# write a py program to build a simple calculator

#1.function for operators
#2.user input
#3.print result

# operators:-1.add(1):sum of mul number
# 		   2.sub(2):diff between 2 number
# 		   3.multi(3):product of mul number.
# 		   4.division(4):quotient of two number.
# 		   5.average(5):avg of multiple number

# function
#add
def add(num1,num2):
	return num1+num2

#sub
def sub(num1,num2):
	return num1-num2

#mul
def mul(num1,num2):
	return num1*num2


#div
def div(num1,num2):
	return num1/num2


#avg
def avg(num1,num2):
	return (num1+num2)/2

print("please select a operator:\n  "\
	    "1.addition\n"\
	    "2.substration\n"\
	  	"3.multiplication\n"\
	    "4.division\n"\
	  	"5.avarage\n")

select=int(input("select operation from 1,2,3,4,5:"))

num1=int(input("enter first number:-"))
num2=int(input("enter second number:-"))

if select==1:
	print("sum of two number is :",add(num1+num2))

elif select==2:
	print("sum of two number is :",sub(num1num2))

elif select==3:
	print("sum of two number is :",mul(num1*num2))

elif select==4:
	print("sum of two number is :",div(num1/num2))

elif select==5:
	print("sum of two number is :",avg((num1+num2)/2))

else:
	print("invalid operation pls again..!!")

