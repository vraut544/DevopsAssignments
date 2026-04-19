students = {}

while True:
    print("\n1. Add Student")
    print("2. Update Student Grade")
    print("3. Print all Student Grades")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input ("Enter student name: ")
        grade = input ("Enter Student grade: ")
        students[name] = grade
        print(f"{name}'s added with grade {grade}")
    
    elif choice == "2":
        name = input("Enter Student name to update the grade: ")
        if name in students:
            grade = input("Enter new grade :")
            students [name] = grade
            print(f"{name}'s grade updated to {grade} ")
        else:
            print("Student not found!!!")
    
    elif choice == "3":
        if students:
            print("\n Student Grades: ")
            for name, grade in students.items():
                print(f"{name} : {grade}")

        else:
            print("No student records found")

    elif choice == "4":
        print("Exiting Program......")
        break

    else:
        print("Invalid choice. Please try again....")
