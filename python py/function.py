def hello():
	print("this is a my first function")
hello()


def sum(a,b):
	print(f"your sum is a :add:={a+b},sub is a :={a-b},mul is a :-{a*b},div is a :-{a/b}")

sum(12,14)


def name(name,age):
	print(f"name is a :-{name},and age is a :-{age}")

name("sahil",21)



# string pallendromis

def string(st):
	rev=""
	for i in range(len(st)-1,-1,-1):
		rev=rev+st[i]

	if rev==st:
		print(f"{st} is pallendromis")
	else:
		print(f"{st} is not a pallendromis")

string("naman")
string("sahil")


# return print
def hi():
	return  "hi,how are you"

print(hi())
