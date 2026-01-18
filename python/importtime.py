import time
h=int(time.strftime('%H'))

if h<=12:
    print("Good Morning Sir")

elif h<=17:
    
    print("Good Afternoon Sir")

elif h>=20:
    print("Good Evening Sir")
else:
    print("GOOD NIGHT SIR")