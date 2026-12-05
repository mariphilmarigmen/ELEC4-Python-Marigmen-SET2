# Name: MARIGMEN, MARIPHIL A.
# Section: IV-BSIT-C
# Activity: P7


class Subject:

    def __init__(self, subject_name):
        self.subject_name = subject_name

    def display_subject(self):
        return self.subject_name


class Student:

    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.__grade = grade  # Private Attribute

    def display_info(self):
        print(f"\nStudent ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Grade: {self.__grade}")

    def get_grade(self):
        return self.__grade

    def set_grade(self, new_grade):

        if 0 <= new_grade <= 100:
            self.__grade = new_grade
            print("Grade updated successfully.")
        else:
            print("Invalid grade. Grade must be between 0 and 100.")

    def update_name(self, new_name):
        self.name = new_name


class Section:

    def __init__(self, section_name):
        self.section_name = section_name
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_students(self):

        print(f"\n===== {self.section_name} =====")

        for student in self.students:
            student.display_info()


# Create Subject
subject1 = Subject("Python Programming")

# Create Students
student1 = Student(
    "2026-001",
    "Mariphil Marigmen",
    89
)

student2 = Student(
    "2026-002",
    "Mary Jane Mamaril",
    91
)

student3 = Student(
    "2026-003",
    "Mariella Ovido",
    90
)

student1.update_name(
    "Mariphil A. Marigmen"
)

student1.set_grade(95)

# Create Section
section = Section("IV-BSIT-C")

# Add students to section
section.add_student(student1)
section.add_student(student2)
section.add_student(student3)

print("Subject:", subject1.display_subject())

# Display all students
section.display_students()