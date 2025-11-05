class Student:
    def __init__(self, name, age, grade, average_score):
        self.name = name
        self.age = age
        self.grade = grade
        self.average_score = average_score

    def update_grade(self):
        self.grade += 1
        print(f"{self.name} у {self.grade} класі")

    def update_age(self):
        self.age += 1
        print(f"{self.name} - {self.age} років")

    def update_score(self, new_score):
        self.average_score = new_score
        print(f"Новий середній бал {self.name}: {self.average_score}")

    def get_info(self):
        print(f"Ім'я: {self.name}\n"
              f"Вік: {self.age}\n"
              f"Клас: {self.grade}\n"
              f"Середній бал: {self.average_score}\n")


student1 = Student("Максим", 14, 9, 10.2)
student2 = Student("Іван", 15, 9, 11.3)
student3 = Student("Олег", 17, 11, 10)

student1.get_info()
student2.get_info()
student3.get_info()

students = [student1, student2, student3]

for student in students:
    print("Перевірка методів:")
    student.get_info()
    student.update_age()
    student.update_grade()
    student.update_score(student.average_score + 0.5)

    print("\nОновлена інформація:")
    student.get_info()