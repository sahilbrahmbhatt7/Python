# type-casting:-  one data to another data converting\
# int():-convert a value to an integer 
# float():-convert a value to an floating point
# str():-convert a value to an string

# list(),tuple(),set(),dict(),bool()

a=1
print(type(a))
b="1"
print(type(b))
c=int(b)
print(type(c))  #converting string to int

name="sahil"
print(type(name))


# there are 2 types of a type-casting:-1.implicit
# 									 2. explicit

# 1.implicit
var1=10
var2=10.5
print(var1+var2)
print(type(var1))
print(type(var2))

# 2.explicit 
# also known as a type conversion is performed manually by the programmer using built in function .

str_num="26"
int_num=int(str_num)
print(int_num)
print(type(int_num))

