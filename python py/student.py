# # Program: Student Result Management System

# # Step 1: Create an empty list to store student records
# students = []

# # Step 2: Take input for 5 students


# for i in range(5):
#     print(f"\nEnter details of student {i+1}")
#     name = input("Enter name: ")
    
#     # Take 3 subject marks
#     marks = []
#     for j in range(3):
#         mark = int(input(f"Enter marks of subject {j+1}: "))
#         marks.append(mark)
    
#     # Step 3: Calculate average
#     avg = sum(marks) / len(marks)

#     # Step 4: Decide grade using if-elif-else
#     if avg >= 90:
#         grade = "A"
#     elif avg >= 75:
#         grade = "B"
#     elif avg >= 50:
#         grade = "C"
#     else:
#         grade = "Fail"
    
#     # Step 5: Store in dictionary
#     record = {
#         "Name": name,
#         "Average": round(avg, 2),
#         "Grade": grade
#     }
    
#     students.append(record)

# # Step 6: Display all results
# print("\n===== Student Result Summary =====")
# for s in students:
#     print(s)


# Program: String and Loop Operations

# Step 1: Take sentence input

# sentence = input("Enter a sentence: ")

# # Step 2: Count vowels
# vowels = "aeiouAEIOU"
# count = 0
# for ch in sentence:
#     if ch in vowels:
#         count += 1

# print("Total vowels:", count)

# # Step 3: Reverse each word
# words = sentence.split()
# reversed_words = []
# for w in words:
#     reversed_words.append(w[::-1])  # reverse using slicing

# reversed_sentence = " ".join(reversed_words)
# print("Reversed sentence:", reversed_sentence)

# # Step 4: Check for word 'Python'
# for w in words:
#     if w.lower() == "python":
#         print("Python is awesome!")
#         break
# else:
#     print("Word not found")

# # Step 5: Store all words in list and print
# print("Word list:", words)


# analysis


# Program: Number Analyzer

numbers = []  # list to store numbers

# Step 1: Input 10 numbers
for i in range(10):
    num = int(input(f"Enter number {i+1}: "))
    numbers.append(num)

positive = negative = zero = 0
even_numbers = []
odd_numbers = []
total = 0

# Step 2: Analyze numbers
for n in numbers:
    # Pass statement (just for syntax use)
    if n == 999:  # just dummy condition
        pass
    
    # Count positive, negative, zero
    if n > 0:
        positive += 1
    elif n < 0:
        negative += 1
    else:
        zero += 1

    # Step 3: Break if number > 50
    if n > 50:
        print(f"Loop broken at number {n}")
        break

    # Step 4: Skip negative numbers using continue
    if n < 0:
        continue

    # Step 5: Even or odd check
    if n % 2 == 0:
        even_numbers.append(n)
    else:
        odd_numbers.append(n)
    
    total += n

# Step 6: Print results
print("\n===== Result Summary =====")
print("Positive numbers:", positive)
print("Negative numbers:", negative)
print("Zero:", zero)
print("Even numbers:", even_numbers)
print("Odd numbers:", odd_numbers)

if len(numbers) > 0:
    average = total / len(numbers)
    print("Sum of numbers:", total)
    print("Average:", round(average, 2))
