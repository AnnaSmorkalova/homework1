class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecture, course, grade):
        if (isinstance(lecture, Lecturer) and course in lecture.courses_attached
                and course in self.courses_in_progress and 0 < grade <= 10):
            if course in lecture.grades:
                lecture.grades[course] += [grade]
            else:
                lecture.grades[course] = [grade]
        else:
            return 'Ошибка'

    def student_avg_grade(self):
        sum_grade = 0
        len_grade = 0
        if not self.grades:
            return 0
        for course_grades in self.grades.values():
            for grade in course_grades:
                sum_grade += grade
                len_grade += 1
        return sum_grade / len_grade

    def __str__(self):
        return (f'Имя: {self.name}\nФамилия: {self.surname}'
                f'\nСредняя оценка за домашние задания: '
                f'{self.student_avg_grade()}'
                f'\nКурсы в процессе изучения: '
                f'{", ".join(self.courses_in_progress)}'
                f'\nЗавершенные курсы: {", ".join(self.finished_courses)}')

    def __lt__(self, other):
        if isinstance(other, Student):
            return self.student_avg_grade() < other.student_avg_grade()
        return 'Ошибка'

    def __gt__(self, other):
        if isinstance(other, Student):
            return self.student_avg_grade() > other.student_avg_grade()
        return 'Ошибка'

    def __eq__(self, other):
        if isinstance(other, Student):
            return self.student_avg_grade() == other.student_avg_grade()
        return 'Ошибка'


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def lecturer_avg_grade(self):
        sum_grade = 0
        len_grade = 0
        if not self.grades:
            return 0
        for course_grades in self.grades.values():
            for grade in course_grades:
                sum_grade += grade
                len_grade += 1
        return sum_grade / len_grade

    def __str__(self):
        return (f'Имя: {self.name}\nФамилия: {self.surname}'
                f'\nСредняя оценка за лекции: {self.lecturer_avg_grade()}')

    def __lt__(self, other):
        if isinstance(other, Lecturer):
            return self.lecturer_avg_grade() < other.lecturer_avg_grade()
        return 'Ошибка'

    def __gt__(self, other):
        if isinstance(other, Lecturer):
            return self.lecturer_avg_grade() > other.lecturer_avg_grade()
        return 'Ошибка'

    def __eq__(self, other):
        if isinstance(other, Lecturer):
            return self.lecturer_avg_grade() == other.lecturer_avg_grade()
        return 'Ошибка'


class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if (isinstance(student, Student) and course in self.courses_attached
                and course in student.courses_in_progress):
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        return f'Имя: {self.name}\nФамилия: {self.surname}'

def hw_avg_grade_by_course(students, course):
    total_grades = []
    for student in students:
        if course in student.grades:
            total_grades.extend(student.grades[course])
    if not total_grades:
        return 0
    return sum(total_grades) / len(total_grades)

def lecture_avg_grade_by_course(lecturers, course):
    total_grades = []
    for lecturer in lecturers:
        if course in lecturer.grades:
            total_grades.extend(lecturer.grades[course])
    if not total_grades:
        return 0
    return sum(total_grades) / len(total_grades)

student1 = Student('Александр', 'Петров', 'М')
student2 = Student('Екатерина', 'Смирнова', 'Ж')

lecturer1 = Lecturer('Дмитрий', 'Иванов')
lecturer2 = Lecturer('Анна', 'Козлова')

reviewer1 = Reviewer('Ольга', 'Николаева')
reviewer2 = Reviewer('Михаил', 'Сидоров')

student1.courses_in_progress += ['Python']
student1.courses_in_progress += ['Git']
student2.courses_in_progress += ['Python']
student2.courses_in_progress += ['Java']

lecturer1.courses_attached += ['Python']
lecturer1.courses_attached += ['Git']
lecturer2.courses_attached += ['Python']
lecturer2.courses_attached += ['Java']

reviewer1.courses_attached += ['Python']
reviewer1.courses_attached += ['Git']
reviewer2.courses_attached += ['Python']
reviewer2.courses_attached += ['Java']

print("1. Reviewer.rate_hw():")
reviewer1.rate_hw(student1, 'Python', 10)
reviewer1.rate_hw(student1, 'Python', 9)
reviewer1.rate_hw(student1, 'Python', 8)

reviewer1.rate_hw(student2, 'Python', 7)
reviewer1.rate_hw(student2, 'Python', 6)

reviewer2.rate_hw(student2, 'Java', 10)
reviewer2.rate_hw(student2, 'Java', 9)

print("Оценки student1:", student1.grades)
print("Оценки student2:", student2.grades)

print("2. Student.rate_lecture():")
student1.rate_lecture(lecturer1, 'Python', 10)
student1.rate_lecture(lecturer1, 'Python', 9)
student2.rate_lecture(lecturer1, 'Python', 8)

student2.rate_lecture(lecturer2, 'Java', 10)
student2.rate_lecture(lecturer2, 'Java', 9)

print("Оценки lecturer1:", lecturer1.grades)
print("Оценки lecturer2:", lecturer2.grades)

print("3. __str__ методы:")
print("student1:")
print(student1)
print("lecturer1:")
print(lecturer1)
print("reviewer1:")
print(reviewer1)

print("4. Сравнения:")
print("student1 > student2:", student1 > student2)
print("lecturer1 > lecturer2:", lecturer1 > lecturer2)
print("student1 == student2:", student1 == student2)

print("5. Средняя оценка по курсам:")
students = [student1, student2]
lecturers = [lecturer1, lecturer2]

print("Средняя оценка за ДЗ по Python:",
      hw_avg_grade_by_course(students, 'Python'))
print("Средняя оценка за лекции по Python:",
      lecture_avg_grade_by_course(lecturers, 'Python'))
print("Средняя оценка за ДЗ по Java:",
      hw_avg_grade_by_course(students, 'Java'))
print("Средняя оценка за лекции по Java:",
      lecture_avg_grade_by_course(lecturers, 'Java'))