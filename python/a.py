# a=20

# a +=10
# print(a)


# a=20

# a -=10
# print(a)

# a=20

# a *=10
# print(a)

# a=20

# a /=10
# print(a)

# a=20

# a **=10
# print(a)



# # write 2 num of sum

# a=int(input("enter your first number :"))
# b=int(input("enter your second number :"))

# sum=(a+b)
# print(sum)



# # side and area

# side=float(input("enter your side:"))

# print("area",side*side)


# # floating number to avarege

# a=float(input("enter first float number:"))
# b=float(input("enter second float number:"))

# print((a+b)/2)

# # int number to print true or false

# a=int(input("enter first values:"))
# b=int(input("enter second values:"))

# sum=(a>=b)
# print(sum)



# # string slicing

# c="sahil brahmbhatt"
# # print(c[0:5:1]


# print(c[6::1])


# name=input("enter your name:")	
# age=int(input("enter your age:"))

# print(f"enter your name {name} and enter your age  {age}")


# print(126>130)

# print((456==456)!=(235==236))

# print(12<10 or 45==56 or 69>70 or 15!=13)

# print(True and bool(0))


# money=int(input("enter your amount:"))

# if money<=10:
# 	print("buy a biscuit ")

# elif money<=20:
# 	print("get by familypack biscuit")

# else:
# 	print("dont't by a biscuit")

# print("ohhh , enjoy!!! ")



#  q.1:

# FirstNumber=int(input("enter your first number: "))
# SecondNumber=int(input("enter your second number:"))

# if FirstNumber>SecondNumber:
#  	print(f"first number is grater:{FirstNumber}")

# elif FirstNumber==SecondNumber:
# 	print(f"{FirstNumber} and {SecondNumber} is equal ")

# else:
# 	print(f"second number is grater :-{SecondNumber}")


# gen=input("pls tell me your gender  character is (m or  f):-")

# if gen=="male":
# 	print(f"good morning sir..")

# elif gen=="female":
# 	print(f"good morning ma'am..")

# else:
# 	print(f"pls select correct character.")

# name=input("enter your name:")
# age=int(input("enter your age:"))

# if age>18:
# 	print(f"{name}    your are aligeble for vote.")
# else:
# 	print(f"{name}    you are not eligible for voting.")







# a=int(input("enter your weather:"))

# if a%2==0:
# 	print(f"your wheather is a even")
# else:
# 	print(f"your wheather is a odd")



a=int(input("enter your leap year:-"))

if a%100==0 and  a%400==0:
	print("this is a leap year")

elif a%100!=0 and  a%4==0:
	print("it s leap year.")
else:
	print("this is not a leap year.")
