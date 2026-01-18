

# # for i in range(20,51,1):
# # 	print(i)

# # for a in range(16,-1,-1):
# # 	print(a)


# # for b in range(-3,-15,-1):
# # 	print(b)

# # for c in range(-5,15,1):
# # 	print(c)

# # # print 5 table:

# # for i in range(5,51,5):
# # 	print(i)


# # # use define

# # n=int(input("which table you want?"))

# # for i  in  range(n,n*10+1,n):
# # 	print(i)

# # a=int(input("konsa table chaiye be?"))

# # for  i in  range(a,a*10+1,a):
# # 	print(i)


# # # string using:-

# # a="brahmbhatt"
# # print(len(a))
# # for i in range(len(a)):
# # 	print(a[i])


# # b="barot0"

# # print(len(b))

# # for i in range(len(b)):
# # 	print(b[i])

# # c="rao"
# # print(len(c))
# # for i in c:
# # 	print(i)


# # # brack,continue

# # for i in range(1,21,1):
# # 	if i==15:
# # 		break
# # 	else:
# # 		print(i)

# # 15 to stop 


# for i in range(1,22,1):
# 	if i==20:
# 		continue
# 	else:
# 		print(i)

# # 20 is skip

# else:


# for i in range(1,20,1):
# 	if i==4:
# 		print(" break value executed")
# 		break
# 	print(i)
# else:
# 	print(" breck value does not executed")
 
# # questions:

# n=int(input("pls tell me number"))
# for i in range(n):
# 	print("hello world")

# n=int(input("enter your number"))

# for i in range(1,n+1,1):
# # 	print(i)

# n=int(input("enter your number"))
# for i in range(n,-1,-1):
# 	print(i)

# a=int(input("enter your number of table"))

# for i in range(1,11):
# 	print(f"{a}  *  {i}   =  {a*i}")

# multiple  table in line to line
# a=int(input("enter first number table"))
# b=int(input("enter second number table"))

# for i in range(a,b+1):
# 	print(f"table of {i}:")
# 	for j in range(1,11):
# 		print(f"{i} * {j} = {i*j}")


# a=int(input("enter your number:-"))

# sum=0

# for i in range(1,a+1):
# 	sum=sum+i

# print(f"your enter the sum is :- {sum}")


# a=int(input("enter your number:-"))
# count=0
# for i in range(1,a+1):
# 	count=count+i
# print(f"enter the count number is a :-{count}")


# factorial number

# n=int(input("enter factorial number:-"))

# fact=1
# for i in range(1,n+1):
# 	fact=fact*i
# print(f"entered fact is a :-{fact}")


# even and odd number print

# n=int(input("enter the number:-"))
# even=0
# odd=0

# for i in range(1,n+1):
# 	if i%2==0:
# 		even=even+i
# 	else:
# 		odd=odd+i
# print(f"enter the even value is :- {even},enter the odd  value is:- {odd}")


# factors

# n=int(input("enter your factors:-"))

# for i in range(1,n+1):
# 	if n%i==0:
# 		print(i)

# factors sum==number
# n=int(input("enter the value:-"))

# sum=0
# for i in range(1,n):
# 	if n%i==0:
# 		sum=sum+i

# if sum==n:
# 	print("perfect number")
# else:
# 	print("comparosed number")


# # primr or not prime

# n=int(input("enter the number:-"))
# count=0
# for i in range(1,n+1):
# 	if n%i==0:
# 		count=count+1

# if count==2:
# 	print(f"number is prime")
# else:
# 	print(f"number is not prime")

# # print(count)


# n="brahmbhatt"

# a=""
# for i in range(len(n)-1,-1,-1):
# 	a = a+n[i]

# print(a)


# pelindrome

# a="naman"

# b=""

# for i in range(len(a)-1,-1,-1):
# 	b=b+a[i]

# if a==b:
# 	print("this is a pellndrome")
# else:
# 	print("this is not a pellndrome")


# using string

a="sdfsogn12413@#$%^&"

char=0
dig=0
spcher=0

for i in a:
	if i.isdigit():
		dig +=1
	elif i.isalpha():
		char+=1
	else:
		spcher +=1

print(f"your digit are {dig}\n your alpha bet are {char}\n your special bet are {spcher}")
