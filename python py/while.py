# # a=1

# # while a <=30:

# # 	print(a)
# # 	a=a+1


# # number print
# b=int(input("enter your number:-"))

# while b >0:
# 	print(b%10)
# 	b=b//10

# # reverse number print

# c=int(input("enter the number:-"))

# rev=0
# while c>0:
# 	rev=rev * 10 +c%10
# 	c=c//10

# print(rev)





# # mix code
# x=int(input("enter your value:-"))

# while x>0:
# 	print(x%10)
# 	x=x//10

# y=int(input("enter your number:-"))
# rev=0
# while y>0:
# 	rev=rev*10+y%10
# 	y=y//10
# print(rev)


# pallidromic number 202

# d=int(input("enter your pallidromic number:-"))
# copy=d
# rev=0

# while d>0:
# 	rev=rev*10+d%10
# 	d=d//10

# if copy==rev:
# 	print('this num is a pallidromic')
# else:
# 	print("this is not a pallidromic")


# number guess

import random
num=random.randint(1,11,)


tries=0

while True:
	guess=int(input("enter your guess number:- "))

	if num==guess:
		tries+=1
		print(f"you are right guess number is {tries} tries")
		break

	elif num<guess:
		print(f"go little lower")
		tries+=1
	elif num>guess:
		print(f"go little higher")
		tries+=1

	else:
		print("sorry you are wrong number")


