class Student:
    def __init__(self, roll, name, marks):
        self.roll = roll
        self.name = name
        self.marks = marks

    def display(self):
        print(f"Roll: {self.roll}, Name: {self.name}, Marks: {self.marks}")



students = []



def add_student():
    roll = int(input("Enter Roll No: "))
    name = input("Enter Name: ")
    marks = float(input("Enter Marks: "))
    students.append(Student(roll, name, marks))
    print("Student added successfully!\n")



def display_students():
    if not students:
        print("No students found\n")
    else:
        for s in students:
            s.display()
    print()



def search_student():
    roll = int(input("Enter Roll No to search: "))
    for s in students:
        if s.roll == roll:
            print("Student Found:")
            s.display()
            return
    print("Student not found\n")



while True:
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        add_student()
    elif choice == 2:
        display_students()
    elif choice == 3:
        search_student()
    elif choice == 4:
        print("Exiting...")
        break
    else:
        print("Invalid choice\n")