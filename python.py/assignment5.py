# 1.print the while loop output in same line.
# 2.print star pattern -using loop
# 3.write a program to find the factorial of a given number.
# 4.count the number of vowels in string.
# 5.find the longest word in a sentenses 	using for loop.
# 6."do while" loop in python -how to do it.
# 7.write a program to print first N number in the fibona  using a while loop..


# 1.print in same line.

# print("hello",sep="*",end="*")
# print("sahil")

# i=1
# while i<4:
# 	print(f"hello sahil{i}",end="*")
# 	i=i+1





# 2.
n=5  #number of rows

for i in range(1,n+1):
	for j in range(1,i+1):
		print("*",end="")
	print()

for i in range(n,0,-1):
	for j in range(1,i+1):
		print("*",end="")
	print()

# short trick
for i in range(1,n+1):
	print("*"*i)
for i in range(n,0,-1):
	print("*"*i)

# pyramid pattern

n=5
for i in range(1,n+1):
	print("  " * (n-i),end = "")
	print("*"*(2*i-1))

for i in range(1,n+1):
	print(" " * (n-i),end = "")
	print("*"*(2*i-1))

# 3.factorial  4=4*3*2*1*

def factorial(n):
	result=1
	while n>0:
		result *=n
		n=n-1
	return result

print(factorial(4))

# 4.vowels

my_string="python"
# vowels=a,e,i,o,
vowels="aeiou"

count=0
for char in my_string:
	if char.lower() in vowels:
		count=count+1
print("number of a vowels are",count)

# 5. longest word
sentence="python is a easy language"
words=sentence.split()
longest_word=""

for word in words:
	if len(word)>len(longest_word):
		longest_word=word
print("the longest word is a",longest_word)

# 6. do while

while True:
	num=int(input("enter number is a grather than 10:-"))

	if num>10:
		print(f"valid number entered :{num}")
		break
	else:
		print("number is not a grather than 10,try again ")



# 7.fibonacci sequence


def fibonacci(n):
	a,b=0,1
	count=0
	while count< n:
		print(a)
		a,b=b,a+b
		count=count+1

fibonacci(10)
