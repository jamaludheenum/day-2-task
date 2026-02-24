class Students:
    def __init__(self, roll_no, name, age):
        self.roll_no = roll_no
        self.name = name
        self.age = age
        
    def __str__(self):
        return f"Roll No: {self.roll_no}, Name: {self.name}, Age: {self.age}"


class StudentSystem:
    def __init__(self):
        self.students = []
    
    def add(self):
        roll_no = input("Enter Roll No: ")
        name = input("Enter Name: ")
        age = input("Enter Age: ")

        student = Students(roll_no, name, age)
        self.students.append(student)

        print("Student added successfully\n")

    def view(self):
        if not self.students:
            print("No student found\n")
            return
        
        print("\n--- Student List ---")
        for student in self.students:
            print(student)
        print()

    def delete(self):
        roll_no = input("Enter Roll No to Delete: ")

        for student in self.students:
            if student.roll_no == roll_no:
                self.students.remove(student)
                print("Student deleted successfully\n")
                return
            else:
                print("Student not found\n")


# Create object
stdsystem = StudentSystem()

# Menu loop
while True:
    print("===== Student Manager =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Delete Student")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        stdsystem.add()
    elif choice == "2":
        stdsystem.view()
    elif choice == "3":
        stdsystem.delete()
    elif choice == "4":
        print("Exiting program...")
        break
    else:
        print("Invalid choice. Try again.\n")