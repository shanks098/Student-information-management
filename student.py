class Student:
    def __init__(self, name, roll_no, grade):
        self.name = name
        self.roll_no = roll_no
        self.grade = grade

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"roll_no: {self.roll_no}")
        print(f"Grade: {self.grade}")
        print('=' * 40)