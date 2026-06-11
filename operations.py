from student import Student
def add_student(students):
    name = input("Enter student name: ")
    roll_no = int(input("Enter student roll number: "))
    for student in students:
        if student.roll_no == roll_no:
            print("Roll number already exists. Student not added.")
            return
    grade = float(input("Enter student grade in percentage of 100: "))
    if not (0 <= grade <= 100):
        print("Invalid grade. Grade should be between 0 and 100.")
        return
    student = Student(name, roll_no, grade)
    students.append(student)
    print("Student added successfully!")

def display_students(students):
    if not students:
        print("No students to display.")
    else:
        for student in students:
            student.display_info()

def search_student(students):
    search_roll = int(input("Enter the roll number of the student to search for: "))
    found = False
    for student in students:
        if student.roll_no == search_roll:
            student.display_info()
            found = True
            break
    if not found:
        print("Student not found.")
def delete_student(students):
    delete_roll = int(input("Enter the roll number of the student to delete: "))
    found = False
    for student in students:
        if student.roll_no == delete_roll:
            students.remove(student)
            print("Student deleted successfully!")
            found = True
            break
    if not found:
        print("Student not found.")
    
def save_students(students):
    with open("students.txt", "w") as file:
        file.write("Name  ,Roll No  ,Grade\n")
        for student in students:
            file.write(f"{student.name}  ,{student.roll_no}  ,{student.grade}\n")
    print("Students saved to students.txt successfully!")