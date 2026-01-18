# a=["apple","banana","cherry"]

# print(a[0])
# print(a[1])
# print(a[2])

# print(a[0:3])
# print(a[-2])


# method:

# 1.
# append:
# l=[1,2,4,5]
# l.append(6)
# print(l)

# # 2. number insert
# l=[1,3,4,5]
# l.insert(1,2)
# print(l)

# # 3.extend

# l=[1,2,3]
# l.extend([4,5,6])
# print(l)

# 4.removes
# L=[1,2,3,4,5,6]
# L.remove(3)
# print(L)

# 5.popped_item
# l=[1,2,3,4]
# l.pop(2)
# print(l)

# 6.index 

# l=[1,2,3,4,5,6]
# l.index(2)
# print(l)

# 7.count

# l=[1,2,3,4,5,6,7]
# l.count(5)
# print(l)

# 8.sort()

# l=[1,2,6,4,5,3]
# l.sort()
# print(l)

# reverse sort
# l=[1,2,6,4,5,3]
# l.sort(reverse=True)
# print(l)

# 9.reverse
# l=[1,2,3,4,5,1,2,3,4]
# l.reverse()
# print(l)

# 10.new number

# l=[1,2,3,4,1,2]
# l.copy()
# print(l)

# 11.clear()

# l=[1,2,3,4,5,6,7,8,9,0]
# l.clear()
# print(l)

# # task

# l=[-45,67,-12,52,-68,71]
# print("all positive number:-")
# for i in l:
# 	if i>0:
# 		print(i)

# print("all negetive number:-")
# for i in l:
# 	if i<0:
# 		print(i)

# 2.mean of element(average)

# l=[120,145,115,45,2,889,588,545]

# l=[120,145,122,88,95,45,66,44,478]

# sum=0

# for i in l:
# 	sum=sum+i

# print(sum/len(l))

# 3.largest list and inndex

# l=[1,231,221,1234,11111,1]
# largest=l[0]
# index=0

# for i in range(len(l)):
# 	if l[i]>largest:
# 		largest=l[i]
# 		index=i

# print(f"your largest number is :{largest} in a index number: {index}")


# l=[1,2,3,4,5]

# largest=l[0]
# index=0

# for i in range(len(l)):
# 	if l[i]>largest:
# 		largest=l[i]
# 		index=i


# print(f"largest number is a {largest} and index number is a {index}")


# smallest number
# l=[1,2,11,2,45,900]

# smallest=l[0]
# index=0

# for i in range(len(l)):
# 	if l[i]<smallest:
# 		smallest=l[i]
# 		index=i
# print(f"smallest number is a {smallest} and index number is a {index}")


# # largest number

# l=[1222,1,111,10000,12133]
# largest=l[0]
# index=0

# for i in range(len(l)):
# 	if l[i] > largest:
# 		largest=l[i]
# 		index=i

# print(f"largest number is a {largest} and index number is a {index}")




# second_largest and largest

# l=[10,21,23,50,25]

# largest=l[0]
# sec_largest=l[0]

# for i in l:
# 	if i>largest:
# 		sec_largest=largest
# 		largest=i
# 	elif i>sec_largest:
# 		sec_largest=i

# print(largest,sec_largest)

# l=[10,21,23,50,25]

# largest=l[0]
# sec_largest=l[0]

# for i  in l:
# 	if i>largest:
# 		sec_largest=largest
# 		largest=i

# 	elif i>sec_largest:
# 		sec_largest=i

# print(sec_largest,largest)



# l=[10,20,30,40,50]

# largest=l[0]
# sec_largest=l[0]


# for i in l:
# 	if i>largest:
# 		sec_largest=largest
# 		largest=i
# 	elif i>sec_largest:
# 		sec_largest=i

# print(largest,sec_largest)



# sorted or not
# list=[1,21,22,19,15]

# list.sort()
# print(list)



l=[1,21,22,19,15]

for i in range(len(l)-1):
	if  l[i]>l[i+1]:
		continue
	else:
		print("your list not sorted.")
		break

else:
	print("sorted list ")
 