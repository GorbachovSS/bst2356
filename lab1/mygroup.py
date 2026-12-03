groupmates = [
    {"name": "Александр", "surname": "Иванов", "exams": ["Информатика", "ЭЗИС", "Web"], "marks": [4, 3, 5]},
    {"name": "Иван", "surname": "Петров", "exams": ["История", "АиГ", "КТП"], "marks": [4, 4, 4]},
    {"name": "Кирилл", "surname": "Смирнов", "exams": ["Философия", "ИС", "КТП"], "marks": [5, 5, 5]},
    {"name": "Анна", "surname": "Кузнецова", "exams": ["Информатика", "Web", "ИС"], "marks": [3, 4, 4]},
    {"name": "Мария", "surname": "Соколова", "exams": ["История", "Философия", "КТП"], "marks": [5, 4, 5]},
]


def print_students(students):
    print("Имя".ljust(15), "Фамилия".ljust(10), "Экзамены".ljust(30), "Оценки".ljust(20))
    for student in students:
        print(student["name"].ljust(15),
              student["surname"].ljust(10),
              str(student["exams"]).ljust(30),
              str(student["marks"]).ljust(20))


def filter_by_average(students, min_average):
    return [s for s in students if sum(s["marks"]) / len(s["marks"]) > min_average]


print("Все студенты:")
print_students(groupmates)

try:
    threshold = float(input("\nВведите минимальный средний балл: "))
    print(f"\nСтуденты со средним баллом выше {threshold}:")
    print_students(filter_by_average(groupmates, threshold))
except ValueError:
    print("Некорректный ввод.")