# Name: MARIGMEN, MARIPHIL A.
# Section: IV-BSIT-C
# Activity: P8


class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(
            f"My name is {self.name} "
            f"and I am {self.age} years old."
        )


class Student(Person):

    def __init__(self, name, age, course):

        super().__init__(name, age)

        self.course = course

    def introduce(self):

        print(
            f"I am {self.name}, "
            f"{self.age} years old, "
            f"and a student taking "
            f"{self.course}."
        )


class Teacher(Person):

    def __init__(self, name, age, subject):

        super().__init__(name, age)

        self.subject = subject

    def introduce(self):

        print(
            f"I am {self.name}, "
            f"{self.age} years old, "
            f"and I teach "
            f"{self.subject}."
        )


# Objects

student1 = Student(
    "Mariphil Marigmen",
    21,
    "BSIT"
)

student2 = Student(
    "Mary Jane Mamaril",
    23,
    "BSIT"
)

teacher1 = Teacher(
    "Mr. Ferrer",
    32,
    "Python Programming"
)

# Polymorphism

people = [
    student1,
    student2,
    teacher1
]

print("===== INHERITANCE AND POLYMORPHISM =====")

for person in people:
    person.introduce()


