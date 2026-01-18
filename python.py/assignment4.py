# assignment 4

#1 formating pi 2 digit
pi=3.14159265359
print(round(pi,2))

print("value of a pi is {:.2f}".format(pi))

print(f"value of pi is a {pi:.2f}")

# 2.

my_string="python course"

print(my_string[2:8:2])
print(len(my_string))

# 3.my_string="sahil", use slicing for extract the middle character.

my_string="sahil"
def mid_str(word):
	middle=int(len(word)/2)
	if len(word)%2==0:
		return word[middle-1:middle+1]
	else:
		return(word[middle])
print(mid_str(my_string))

# 4. remove the first 3 and last 3 character:given my_string="regression anaylyst", remove the first 3 and last 3 

my_string="regression anaylyst"
print(len(my_string))
print(my_string[3:-3])

# 5. substring 4 character from the end to the last character:for my_string="classification",
	 # slice the string starting from the 4th character the end the last character.

my_string="classfication"
print(my_string[-4:])
 
# 6. how to reverse a string using py  string mwethod? using step

word="pyhton"
print(word[::-1])

# 7.write a python function to check if a string is a palindrome using string method

word="madam"
word2="sahil"
def is_palindrome(s):
	if s==s[::-1]:
		print(f"{s} is a palindrome")
	else:
		print(f"{s} is a not a palindrome")

is_palindrome(word)
is_palindrome(word2)

# 8.diff between find() and index() in python

word="he;lloo  kya hal chal"
print(word.find("h"))
# print(word.index(0))