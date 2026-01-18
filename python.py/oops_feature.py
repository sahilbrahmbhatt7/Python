# there are 4 features in oopes:-
# 1. abstraction
# 2. encapsulation
# 3. inheritance
# 4. polymorphism
# use cases

# 1. abstarction:hidden unnessesory details for users threw method. 

class student:           #class
	def __init__(self,name,grade,percentage,team):   #method
		self.name=name     #attribute
		self.grade=grade
		self.percentage=percentage   #attribute
		self.team=team

	def student_details(self):    #method    #abstraction use
		print(f"{self.name} is in class{self.grade} with {self.percentage+2}% and is in team {self.team}") 
		 #hidden from users


team1="a"
team2="b"
# object

student1 =student("sahil",12,90,team1)
print(student1.name,student1.grade)

student2 =student("barot",10,80,team2)
print(student2.name,student2.grade)

student1.student_details()
student2.student_details()



# 2. encapsulation:- restrict access to certain attributes or method to protect data 
# 					and enforce controlled access.


class student:           #class
	def __init__(self,name,grade,percentage,team):   #method
		self.name=name     #attribute
		self.grade=grade
		self.__percentage=percentage   #attribute   # double underscore limits access .
		self.team=team

	def student_details(self):    #method    #abstraction use
		print(f"{self.name} is in class{self.grade} with {self.percentage+2}% and is in team {self.team}") 
		 #hidden from users

	def get_percentage(self):
		return self.__percentage


team1="a"
team2="b"
# object

student1 =student("sahil",12,90,team1)
print(student1.name,student1.grade)

student2 =student("barot",10,80,team2)
print(student2.name,student2.grade)

# student1.student_details()
# student2.student_details() #error
print(student1.get_percentage())

# # 3. inheritance:- allows one class (child class) to reuse the property and method of another class(parent class).



# # parent class
# class student:           #class
# 	def __init__(self,name,grade,percentage,team):   #method
# 		self.name=name     #attribute
# 		self.grade=grade
# 		self.percentage=percentage   #attribute
# 		self.team=team

# 	def student_details(self):    #method    #abstraction use
# 		print(f"{self.name} is in class{self.grade} with {self.percentage+2}% and is in team {self.team}") 
# 		 #hidden from users


# team1="a"
# team2="b"
# # object

# student1 =student("sahil",12,90,team1)
# print(student1.name,student1.grade)

# student2 =student("barot",10,80,team2)
# print(student2.name,student2.grade)

# # student1.student_details()
# # student2.student_details()

# # child class

# class graduatestudent(student):    # graduate child class inherit property andd methods  from student parent class. 
# 	def __init__(self,name,grade,percentage,stream):   # parametr from parent classs and new in child class
# 		super().__init__(name,grade,percentage)           # call parent class initilized
# 		self.stream=stream   # new attribute 	in child class


# 	def student_details(self):
# 		super().student_details()
# 		print(f"stream is a {self.stream}")

# # object
# grad_student1=graduatestudent("brahmbhatt",12,88,"mscit")

# print(grad_student1.stream)
# print(student1.percentage)

# 4. polymorphism:- sem method ka name diff class ke under  diff tarike se behave karta hai diff output deta hai..


class student:           #class
	def __init__(self,name,grade,percentage,team):   #method
		self.name=name     #attribute
		self.grade=grade
		self.__percentage=percentage   #attribute   # double underscore limits access .
		
	def student_details(self):    #method    #abstraction use
		print(f"{self.name} is in class{self.grade} with {self.percentage+2}% and is in team {self.team}") 
		 #hidden from users




# object

student1 =student("sahil",12,90)
# print(student1.name,student1.grade)

student2 =student("barot",10,80)
# print(student2.name,student2.grade)


 # child class

class graduatestudent(student):     
	def __init__(self,name,grade,percentage,stream):  
		super().__init__(name,grade,percentage)           
		self.stream=stream  


	def student_details(self):       #method
		print(f"{self.name}is in class{self.grade} with {self.percentage} and from stream is a {self.stream}")

# object


student1 =student("sahil",12,90)

grad_student1=graduatestudent("brahmbhatt",12,88,"mscit")

student1.student_details()
grad_student1.student_details()