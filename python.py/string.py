# string:-it is a sequence of character in python in single ,double,triple quotes

# example:-
print("hello world..!!")
print('''"quotes"and 'single quotes' can be trickly''')

# formating string:- a formating string is a way to insert variable or expression inside a string..

# format string:- old styleformating(%operators)
# 				str.format()method
# 				f-string

name="sahil"
age=21
print("my name is a %s and i am %d."%(name,age))

name="sahil"
age=21
print("my name is a {} and i am {}.".format(name,age))


name="sahil"
age=21
print(f"my name is a {name} and i am {age}.")



# string:--string indexing
# 		 string slicing
# 		 string method

# string indexing:-you can access indivisual chrarcter in a string using their index.
# python has zero indexing ,means first character has an index of 0 index.

# index:- positive and negative indexing 

 # positive: like "sahil " then index:0="s",1="a",2="h",3="i",4="l"

# negative : like "sahil " then index:-5="s",-4="a",-3="h",-2="i",-1="l"
# positive
my_name="sahil"
print(my_name[0])
my_name="sahil"
print(my_name[1])
my_name="sahil"
print(my_name[2])
my_name="sahil"
print(my_name[3])
my_name="sahil"
print(my_name[4])

# negative
my_name="sahil"
print(my_name[-1])
my_name="sahil"
print(my_name[-2])
my_name="sahil"
print(my_name[-3])
my_name="sahil"
print(my_name[-4])
my_name="sahil"
print(my_name[-5])


# string slicing: ==- it is a feature that enable accesing parts of the sequence..

# syntax:-string[start:end:step]
my_name="sahil"
print(my_name[0:5:2])

# method: ==-

# len()
# upper()
# lower()
# strip()
# count()
# find()
# title()
# split()
# replace(old,new)

word="hello , madhav"

print(len(word))
print(word.upper())

print(word.lower())

print(word.count("a"))

print(word.find("a"))

print(word.split(","))
print(word.split("m"))

print(word.replace("madhav","sahil"))

print(word.title())


word2="hello  ,  world" 
print(len(word2))
print(word2.strip())

zword=("sahil","is","a","great")

print("-".join(zword))