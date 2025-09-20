class Student:
    def __init__(self, student_id, name, age, grade, dob, subjects):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.grade = grade
        self.dob = dob
        self.subjects = subjects

    def __str__(self):
        return (f"Student ID: {self.student_id} | Name: {self.name} | "
f"Age: {self.age} | Grade: {self.grade} | "
f"Subjects: {', '.join(self.subjects)}")


class StudentOrganizer:
    def __init__(self):
        self.students = {}

    def add_student(self):
        print("\nEnter student details:")
        student_id = input("Student ID: ")
        name = input("Name: ")
        age = int(input("Age: "))
        grade = input("Grade: ")
        dob = input("Date of Birth (YYYY-MM-DD): ")
        subjects = input("Subjects (comma-separated): ").split(",")
        subjects = [sub.strip() for sub in subjects]

        student = Student(student_id, name, age, grade, dob, subjects)
        self.students[student_id] = student
        print("\nStudent added successfully!\n")

    def display_all_students(self):
        print("\n-Display All Students -")
        if not self.students:
            print("No students found.\n")
        else:
            for student in self.students.values():
                print(student)
        print()

    def update_student(self):
        student_id = input("Enter Student ID to update: ")
        if student_id in self.students:
            print("Enter new details (leave blank to keep old value):")
            student = self.students[student_id]

            name = input(f"Name ({student.name}): ") or student.name
            age = input(f"Age ({student.age}): ")
            grade = input(f"Grade ({student.grade}): ") or student.grade
            dob = input(f"Date of Birth ({student.dob}): ") or student.dob
            subjects = input(f"Subjects ({', '.join(student.subjects)}): ")

            student.name = name
            student.age = int(age) if age else student.age
            student.grade = grade
            student.dob = dob
            student.subjects = [s.strip() for s in subjects.split(",")] if subjects else student.subjects

            print("Student updated successfully!\n")
        else:
            print("Student not found.\n")

    def delete_student(self):
        student_id = input("Enter Student ID to delete: ")
        if student_id in self.students:
            del self.students[student_id]
            print("Student deleted successfully!\n")
        else:
            print("Student not found.\n")

    def display_subjects(self):
        subjects = set()
        for student in self.students.values():
            subjects.update(student.subjects)

        print("\n- Subjects Offered -")
        if subjects:
            print(", ".join(subjects))
        else:
            print("No subjects found.")
        print()


def main():
    organizer = StudentOrganizer()

    while True:
        print("Welcome to the Student Data Organizer!\n")
        print("Select an option:")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Update Student Information")
        print("4. Delete Student")
        print("5. Display Subjects Offered")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            organizer.add_student()
        elif choice == "2":
            organizer.display_all_students()
        elif choice == "3":
            organizer.update_student()
        elif choice == "4":
            organizer.delete_student()
        elif choice == "5":
            organizer.display_subjects()
        elif choice == "6":
            print(" Goodbye!")
            break
        else:
            print(" Try again.\n")


if __name__ == "__main__":
    main()