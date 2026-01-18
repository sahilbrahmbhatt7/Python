# loops in python

# loops type:--

# 				while loop
# 				for loop

# range function
# loop control statement

# loops:---it enable you to perform repetitive tasks efficiently without writting redundant code.
# just like (list,tuple,string,range)

# type:
# 		while loop
# 		for loops
# 		nested loops

# 1.while loop:-- the while loop repeatedly executes a block of code as long as a given condition remaining true..

# example:- print number from 0 to 3

count=0
while count<4:
	print(count)
	count=count+1

# 2.for loop : ---=  the for loop in python is used to iterate over a sequence(such as a list,tuple,dict,set,string)..
language="python is a first and easy language"
for x in language:
	print(x)       

for i in range(20):
	print(i)

for i in range(1,20,2):     #start,stop,step argument
 	print(i)

for i in range(10,100,10):
	print(i)
else:
	print("for loop endedde")


# loop control statements:it statement allows you to alter the normal flow of a loop...
# 	while loops causes:					
# 						pass statements
# 						break statements
# 						continue statements

# pass statements:-it is used as a placeholder for the future code,and runs entire code without error..


# for i in range(5):
# 	pass

count=5
while count>0:
	if count==3:
		pass
	else:
		print(count)

	count-=1


# brack statement:- jo bhi value ho gi vahase break ho jayega

for i in range(5):
	if i==3:
		break
	print(i)

# continue statement: means ke variable jo bhi diya hai vo skip ho jayega 

for i in range(5):
	if i==3:
		continue
	print(i)

count=5
while count>5:
	if count==3:
		continue
	else:
		print(count)
	count-=1