def add_student():
    name = input("Enter student name: ")
    with open("students.txt", "a") as file:
        file.write(name + "\n")
    print("Student added successfully!")

def display_students():    #This function is used to display students
    try:
        with open("students.txt", "r") as file:
            print(file.read())
    except FileNotFoundError:
        print("No student records found.")

def count_students():
    try:
        with open("students.txt", "r") as file:
            students = file.readlines()
            print("Total students:", len(students))
    except FileNotFoundError:
        print("No student records found.")

while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Count Students")
    print("4. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        count_students()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Try again.")