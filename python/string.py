# in python, anything that you enclose between single and double quotes marks in considered a string

# a strong is essentially a sequence or array of textual data
# string  are used when working with unicode characters

name="sahil"
print("hello,"+name)
name="sahil"
friend="roshan"
anotherfriend="lavesh"
apple='''hi",hello,"i want to eat apple'''
print("hello,"+apple)
print(apple)
print(name[0])

# looping throught string using for loop:
#     for character in name:
#     		print(character)
# loop: black box to help the string character one by one print.

# 1.lenght of a string: we can find the lenght of a string using len()function

fruit="mango"
mangolen=len(fruit)
print(fruit)
print(mangolen)
print(fruit [0:4]) 
# including  0 but not 4
print(fruit [1:3])
print(fruit [0:-3])
print(fruit [-1:-3])
