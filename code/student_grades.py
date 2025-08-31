
students = {}

while True:
    print("\nOptions:")
    print("1. Add Student")
    print("2. Update Grade")
    print("3. Print All Grades")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        grade = input("Enter student grade: ")
        students[name] = grade
        print("Student added.")
    elif choice == "2":
        name = input("Enter student name to update: ")
        if name in students:
            grade = input("Enter new grade: ")
            students[name] = grade
            print("Grade updated.")
        else:
            print("Student not found.")
    elif choice == "3":
        print("\nAll Students and Grades:")
        for name, grade in students.items():
            print(f"{name}: {grade}")
    elif choice == "4":
        print("Exiting...")
        break
    else:
        print("Invalid choice. Try again.")
