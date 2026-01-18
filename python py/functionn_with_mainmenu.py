# -----------------------------
# 🔹 Step 1: Define all functions first
# -----------------------------

# 1️⃣ Check Prime Number
def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True


# 2️⃣ Remove Duplicates
def remove_duplicates(lst):
    new_list = []
    for x in lst:
        if x not in new_list:
            new_list.append(x)
    return new_list


# 3️⃣ Linear Search
def linear_search(lst, x):
    for i in range(len(lst)):
        if lst[i] == x:
            return i
    return -1


# 4️⃣ Binary Search
def binary_search(lst, x):
    lst.sort()
    low, high = 0, len(lst) - 1
    while low <= high:
        mid = (low + high) // 2
        if lst[mid] == x:
            return mid
        elif lst[mid] < x:
            low = mid + 1
        else:
            high = mid - 1
    return -1


# 5️⃣ Find Maximum
def find_max(lst):
    return max(lst) if lst else None


# 6️⃣ Find Minimum
def find_min(lst):
    return min(lst) if lst else None


# 7️⃣ Rearrange List (Prime Ascending + Non-Prime Descending)
def rearrange(lst):
    lst = remove_duplicates(lst)
    primes = sorted([n for n in lst if is_prime(n)])
    non_primes = sorted([n for n in lst if not is_prime(n)], reverse=True)
    return primes + non_primes


# -----------------------------
# 🔹 Step 2: Main Menu System
# -----------------------------
nums = []

while True:
    print("\n========= MENU =========")
    print("1. Add elements")
    print("2. Search element")
    print("3. Maximum element")
    print("4. Minimum element")
    print("5. Rearrange (Prime Asc + Non-Prime Desc)")
    print("6. Exit")
    print("========================")

    choice = input("Enter your choice: ")

    # 1️⃣ Add elements
    if choice == '1':
        new_nums = list(map(int, input("Enter numbers separated by space: ").split()))
        nums.extend(new_nums)
        print("Numbers added successfully!")

    # 2️⃣ Search element
    elif choice == '2':
        if not nums:
            print("List is empty!")
        else:
            x = int(input("Enter number to search: "))
            method = input("Search method (a = Linear / b = Binary): ")
            if method == 'a':
                pos = linear_search(nums, x)
            else:
                pos = binary_search(nums, x)
            if pos != -1:
                print(f"{x} found at position {pos}")
            else:
                print(f"{x} not found.")

    # 3️⃣ Maximum element
    elif choice == '3':
        if nums:
            print("Maximum element:", find_max(nums))
        else:
            print("List is empty!")

    # 4️⃣ Minimum element
    elif choice == '4':
        if nums:
            print("Minimum element:", find_min(nums))
        else:
            print("List is empty!")

    # 5️⃣ Rearrange list
    elif choice == '5':
        if nums:
            print("Rearranged List:", rearrange(nums))
        else:
            print("List is empty!")

    # 6️⃣ Exit
    elif choice == '6':
        print("Exiting program...")
        break

    else:
        print("❌ Invalid choice! Please try again.")
