# what is oops
# why is required
# class and object
# attribute and method
# __init__method(constructor)
# abstraction
# encapsulation
# inheritence
# polymorphism

# there are two types programming:1.procedual programming
# 								2.oops:-object oriented programming


# class(bluprint)
# attributes(properties)
# methods(action/behaviour)
# object(product)

# def function (function=method)
# variable=attribute

# a way of organized code by creating "blue print" (called classes) to represent real
# world things like a student,car,house..

# class:- a class is a bluprint or template for creating object
# it defines the properties(attributes) and action (methods) that object type will have.

# object:-an object is a specific instance of a class.
# it has actual data based on the bluprint defined by the class.


#students details..
# using list --creating std records

# student_1=["sahil",10]  #name and grade
# student_2=["brahmbhatt",12]

# print(f"{student_1[0]} is in a class{student_1[1]}")

# print(f"{student_2[0]} is in a class{student_2[1]}")

# why:-
# 1.models real world problems:-mimics real world   entire for easier understanding.
# 2.code reusabilitu:- encourage reusable,modular,organized code.
# 3.easier maintain:- oop organized code to into small,managed parts(object,class).
# 4.encapsulation:-it protect data integrity and privacy by bundding data and method.
# 5.flexibility and scalability:-it easier to add new feature without affecting existing code.

# using oops--creating std record
# class-blueprint

# oops-questions :-1define a student with attributes name,grade,percentage and team.
# 					include an __init__ method to initialize attributes.
# 					add method std details in format

# 				  2. two teams as string variable.
# 				  3.two subject objects,each belonging to one  of the teams.
# 				  4. call the student_details methods thair detail  
class student:           #class
	def __init__(self,name,grade,percentage,team):   #method
		self.name=name     #attribute
		self.grade=grade
		self.percentage=percentage   #attribute
		self.team=team

	def student_details(self):    #method
		print(f"{self.name} is in class{self.grade} with {self.percentage}% and is in team {self.team}")


team1="a"
team2="b"
# object

student1 =student("sahil",12,90,team1)
print(student1.name,student1.grade)

student2 =student("barot",10,80,team2)
print(student2.name,student2.grade)

student1.student_details()
student2.student_details()
# use dict
print(student1.__dict__)
print(student2.__dict__)
 	 	 		 	

#modify object property(attribute)

student1.percentage=98
print(student1.__dict__)


# delete object property
del student1.percentage
print(student1.__dict__)

# delete object
# del student1
# print(student1)

