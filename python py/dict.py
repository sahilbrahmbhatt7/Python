# # dict={"name":"john","age":20}
# # print(dict)

# # d={10:100,20:200,30:300,40:400}

# # print(d[20])

# # d[20]=2000
# # print(d)

# # d[50]=500
# # print(d)  #create 

# # d[10]=1000
# # print(d)  #update

# # del d[50]

# # print(d)  #delete

# # # loop

# # a={10:100,20:200,30:300,40:400}

# # for i in a:
# # 	print(d[i])

# # 	# values

# # b={10:100,20:200,30:300,40:400}

# # for i in b.values():
# # 	print(i)

# # # keys

# # c={10:100,20:200,30:300,40:400}

# # for i in c.keys():
# # 	print(i)

# # method


# # d={10:100,20:200,30:300,40:400}

# # # d.clear() 


# # print(d.items())

# # print(d.popitem())
# # merge 2 dict

# d1={10:100,20:200,30:300}
# d2={40:400,50:500,60:600}

# for i in d2:
# 	d1[i]=d2[i]

# print(d1)

# # sum
# a={10:100,20:200,30:300}
# b={40:400,50:500,60:600}

# for i in b:
# 	a[i]=b[i]

# print(a)

# # sum
# a={10:100,20:200,30:300}

# sum=0

# for i in a:
# 	sum=sum+a[i]

# print(sum)

# dict frequent count every element


# a=[1,1,1,2,3,5,5,8,8,7,7,7]
# d={}

# for i in a:
# 	if i in d.keys():
# 		d[i] +=1
# 	else:
# 		d[i]=1

# print(d)

# combo the element

a={10:100,20:200,40:300}
b={40:400,50:500,60:600}

for i  in b:
	if i  in a.keys():
		a[i]+=b[i]
	else:
		a[i]=b[i]

print(a)