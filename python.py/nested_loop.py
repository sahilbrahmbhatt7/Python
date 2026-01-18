# nested loops:--

# loops inside another loop is a nested loop..
# this means that for every single time the outer loop runs,the inner loop runs all of its 
# iterations.

# why:--

#    	 1. handling multi-dimensional data:-matrix,list,grids.
#    	 2. complex iterations-operations depends on multiple variable or dimensional
#    	 3. pattern generations:-creating patterns, such as in graphics or games.. 

# loops in pytjon--nested loops

# outer_loop:
# 	  inner_loop:
# 	     #block of code for inner loop

# print num 1 to 3 3 bar print 
for i  in range(3):
	for num in range(5):
		print(num)
	print("---")


i=1

while i<4:
	for j in range(1,4):
		print(j)
	print("---")
	i=i+1

# print prime number between range of 2 to 10 using nested loop:

for num in range(2,20):
	for i in range(2,num):
		if num  %i ==0:
			break
	else:
			print(num)
