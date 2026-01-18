students = []   # empty list to store student records

while True:
    print("\n========= STUDENT MENU =========")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Result (Average & Pass/Fail)")
    print("5. Exit")
    print("================================")

    choice = input("Enter your choice: ")

    # 1️⃣ Add Student
    if choice == '1':
        name = input("Enter student name: ")
        age = int(input("Enter age: "))
        m1 = float(input("Enter marks in Subject 1: "))
        m2 = float(input("Enter marks in Subject 2: "))
        m3 = float(input("Enter marks in Subject 3: "))

        student = {"name": name, "age": age, "marks": [m1, m2, m3]}
        students.append(student)
        print("✅ Student added successfully!")

    # 2️⃣ Display All Students
    elif choice == '2':
        if not students:
            print("❌ No student data available!")
        else:
            print("\n===== All Students =====")
            for s in students:
                print(f"Name: {s['name']}, Age: {s['age']}, Marks: {s['marks']}")

    # 3️⃣ Search Student by Name
    elif choice == '3':
        search_name = input("Enter name to search: ")
        found = False
        for s in students:
            if s["name"].lower() == search_name.lower():
                print(f"\n✅ Found Student: {s['name']}, Age: {s['age']}, Marks: {s['marks']}")
                found = True
        if not found:
            print("❌ Student not found!")

    # 4️⃣ Result (Average + Pass/Fail)
    elif choice == '4':
        if not students:
            print("❌ No student data available!")
        else:
            print("\n===== Student Results =====")
            for s in students:
                avg = sum(s["marks"]) / 3
                if avg >= 33:
                    result = "Pass"
                else:
                    result = "Fail"
                print(f"Name: {s['name']}, Average: {avg:.2f}, Result: {result}")

    # 5️⃣ Exit
    elif choice == '5':
        print("Exiting program... 👋")
        break

    else:
        print("❌ Invalid choice! Please try again.")
