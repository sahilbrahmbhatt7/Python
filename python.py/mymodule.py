# # moduls:-  a module a single file (py) containing python code.it can include function,classes and 
# 			# variable that you can reuse in other program..

# # create module
# def say_hello(name):
# 	return print(f"hello,{name}!")

# #use the module:
# import mymodule
# greetings.say_hello("sahil")


# # packages: it is a collection of module organized in directories(folder) with an_init_.py file. it allows you to structure your python project logically.py


# my_package/
# 			_init_.py
# 			math_utils.py
# 			string_utils.py

# syntax:- from my_package import <package_name>

# example:- from my_package import math_utils, string_utils



def say_hello(name):
	return print(f"hello, {name}")


def say_by(name):
	return print(f"hello, {name},take care..!")

person1={"name":"sahil","age":21}