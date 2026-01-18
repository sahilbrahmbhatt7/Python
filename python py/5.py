def is_prime(num):
    """Check if number is prime"""
    if num < 2:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True


def remove_duplicates(nums):
    """Remove duplicates while preserving order"""
    new_list = []
    for n in nums:
        if n not in new_list:
            new_list.append(n)
    return new_list


def rearrange(nums):
    """Rearrange list: primes ascending, non-primes descending"""
    nums = remove_duplicates(nums)
    prime_nums = sorted([n for n in nums if is_prime(n)])
    non_prime_nums = sorted([n for n in nums if not is_prime(n)], reverse=True)
    return prime_nums + non_prime_nums


# ---- Main Menu ----
nums = []

while True:
    print("\n----- MENU -----")
    print("1. Add")
    print("2. Search (input -> 30)")
    print("   a. Linear")
    print("   b. Binary")
    print("3. Max")
    print("4. Min")
    print("5. Sort (Prime Asc + Non-Prime Desc)")
    print("6. Exit")

    choice = input("Enter your choice: ")

    # 1️⃣ ADD
    if choice == '1':
        new_nums = list(map(int, input("Enter numbers separated by space: ").split()))
        nums.extend(new_nums)
        print("Numbers added successfully!")

    # 2️⃣ SEARCH
    elif choice == '2':
        search_val = int(input("Enter value to search: "))

        method = input("Choose method (a=Linear, b=Binary): ")

        if method == 'a':
            # Linear Search
            if search_val in nums:
                print(f"{search_val} found at position {nums.index(search_val)}")
            else:
                print(f"{search_val} not found.")
        elif method == 'b':
            # Binary Search (only works if list sorted)
            nums.sort()
            low, high = 0, len(nums) - 1
            found = False
            while low <= high:
                mid = (low + high) // 2
                if nums[mid] == search_val:
                    found = True
                    print(f"{search_val} found at position {mid}")
                    break
                elif nums[mid] < search_val:
                    low = mid + 1
                else:
                    high = mid - 1
            if not found:
                print(f"{search_val} not found.")

    # 3️⃣ MAX
    elif choice == '3':
        if nums:
            print("Maximum:", max(nums))
        else:
            print("List is empty!")

    # 4️⃣ MIN
    elif choice == '4':
        if nums:
            print("Minimum:", min(nums))
        else:
            print("List is empty!")

    # 5️⃣ SORT (Prime first ascending, Non-prime descending)
    elif choice == '5':
        if nums:
            sorted_nums = rearrange(nums)
            print("Sorted List:", sorted_nums)
        else:
            print("List is empty!")

    # 6️⃣ EXIT
    elif choice == '6':
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Try again.")
