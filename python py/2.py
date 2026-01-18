
a=int(input("enter your temprature:-"))

if a < 0:
	print("freazing cold.")

elif a >=0 and a < 10:
	print("very cold")
elif a >=10 and a <20:
	print(" cold")
elif a >=20 and a <30:
	print("pleasant")
elif a >=30 and a <40:
	print("hot")
elif a >=40 and a <50:
	print("very hot")

else:
	print("bahar mat niklana..")