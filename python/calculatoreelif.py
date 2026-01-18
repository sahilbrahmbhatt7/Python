# You can also create a calculator with elif statement :-


num1= int(input('enter the value 1: = '))
num2= int(input('enter the value 2: = '))

OPR=input('Enter the OPR..')
if OPR=='+':
    print(num1+num2)
elif OPR=='-':
    print(num1-num2)
elif OPR=='*':
    print(num1*num2)
elif OPR== '/':
    print(num1/num2)
elif OPR=='**':
    print(num1**num2)
else:
    print('Invalid OPR')