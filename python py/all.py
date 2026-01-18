# Write a Python program that:

# Asks the user to enter 5 numbers (integers).

# Stores them in a list.

# Uses a loop to calculate:

# The sum of all numbers

# The average of the numbers

# The largest number

# The smallest number


a = int(input("Enter number 1: "))
b = int(input("Enter number 2: "))
c = int(input("Enter number 3: "))
d = int(input("Enter number 4: "))
e = int(input("Enter number 5: "))


total = 0
largest = a
smallest = a


for num in (a, b, c, d, e):  
    total += num
    if num > largest:
        largest = num
    if num < smallest:
        smallest = num


average = total / 5

print("\nResults:")
print("Sum =", total)
print("Average =", average)
print("Largest =", largest)
print("Smallest =", smallest)
