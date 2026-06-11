from student import Student
import operations as op
students = []
try:
    with open("students.txt", "r") as file:
        next(file)  # Skip header line
        for line in file:
            name, roll_no, grade = line.strip().split(",")
            student = Student(name.strip(), int(roll_no.strip()), grade.strip())
            students.append(student)
except FileNotFoundError:
    pass

while True:
    print("1. Add Student")
    print("2. Display Students") 
    print("3. Search Students") 
    print("4. Delete Student")
    print("5. Save Students")  
    print("6. Exit")
    choice = input("Enter your choice: ")
    print('='*40)
    if choice == '1':
        op.add_student(students)
        print('='*40)
    elif choice == '2':
        op.display_students(students)
        print('='*40)
    elif choice == '3':
        op.search_student(students)
        print('='*40)
    elif choice == '4':
        op.delete_student(students)
        print('='*40)
    elif choice == '5':
        op.save_students(students)
        print('='*40)
    elif choice == '6':
        break
    else:
        print("Invalid choice. Please try again.")