a=int(input("enter first value:"))
b=int(input("enter second values:"))
# a=1
# b=1000
for n in range(a,b+1):
 if sum(int(i)**len(str(n))for i in  str(n))==n:
     print(n)

