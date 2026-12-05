# Name: MARIGMEN, MARIPHIL A.
# Section: IV-BSIT-C1
# Activity: P5

FILE_NAME = "students.txt"

students = []


def load_students():
    global students

    students = []

    try:
        with open(FILE_NAME, "r") as file:

            for line in file:

                data = line.strip().split("|")

                if len(data) == 4:

                    students.append({
                        "id": data[0],
                        "name": data[1],
                        "course": data[2],
                        "average": float(data[3])
                    })

    except FileNotFoundError:
        students = []


def save_students():

    with open(FILE_NAME, "w") as file:

        for student in students:

            file.write(
                f"{student['id']}|"
                f"{student['name']}|"
                f"{student['course']}|"
                f"{student['average']}\n"
            )


def add_student():

    try:

        student_id = input("Student ID: ")
        name = input("Full Name: ")
        course = input("Course/Section: ")
        average = float(input("General Average: "))

        students.append({
            "id": student_id,
            "name": name,
            "course": course,
            "average": average
        })

        save_students()

        print("Student record saved successfully.")

    except ValueError:
        print("Invalid average. Numbers only.")


def display_students():

    if len(students) == 0:
        print("No records found.")
        return

    print("\n===== STUDENT RECORDS =====")

    for student in students:

        print(
            f"ID: {student['id']} | "
            f"Name: {student['name']} | "
            f"Course: {student['course']} | "
            f"Average: {student['average']}"
        )


def search_student():

    student_id = input("Enter Student ID: ")

    for student in students:

        if student["id"] == student_id:

            print("\nRecord Found")
            print(
                f"ID: {student['id']}\n"
                f"Name: {student['name']}\n"
                f"Course: {student['course']}\n"
                f"Average: {student['average']}"
            )
            return

    print("Student not found.")


def update_student():

    student_id = input("Enter Student ID to update: ")

    for student in students:

        if student["id"] == student_id:

            try:

                student["name"] = input(
                    "New Name: "
                )

                student["course"] = input(
                    "New Course/Section: "
                )

                student["average"] = float(
                    input(
                        "New General Average: "
                    )
                )

                save_students()

                print("Record updated.")

                return

            except ValueError:

                print(
                    "Invalid average."
                )

                return

    print("Student not found.")


load_students()

while True:

    print("\n===== STUDENT FILE SYSTEM =====")
    print("1. Add Student")
    print("2. Display All")
    print("3. Search by ID")
    print("4. Update Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        add_student()

    elif choice == "2":

        display_students()

    elif choice == "3":

        search_student()

    elif choice == "4":

        update_student()

    elif choice == "5":

        print("Program terminated.")
        break

    else:

        print("Invalid choice.")