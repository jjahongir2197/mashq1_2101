class Student:
    def __init__(self, sid, name):
        self.sid = sid
        self.name = name
        self.grades = {}

    def add_grade(self, subject, grade):
        self.grades[subject] = grade

    def average(self):
        if not self.grades:
            return 0
        return sum(self.grades.values()) / len(self.grades)

    def info(self):
        return f"{self.sid} | {self.name} | O‘rtacha: {self.average():.2f}"


class University:
    def __init__(self):
        self.students = {}

    def add_student(self, s):
        self.students[s.sid] = s

    def add_grade(self, sid, subject, grade):
        self.students[sid].add_grade(subject, grade)

    def show_students(self):
        for s in self.students.values():
            print(s.info())


uni = University()

while True:
    print("\n1. Student qo‘shish")
    print("2. Baho qo‘shish")
    print("3. Studentlar")
    print("0. Chiqish")

    c = input(">>> ")

    if c == "1":
        i = input("ID: ")
        n = input("Ism: ")
        uni.add_student(Student(i, n))

    elif c == "2":
        i = input("ID: ")
        f = input("Fan: ")
        b = int(input("Baho: "))
        uni.add_grade(i, f, b)

    elif c == "3":
        uni.show_students()

    elif c == "0":
        break
