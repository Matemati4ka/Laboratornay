# Список студентов (как требуется в задании)
groupmates = [
    {
        "name": "Александр",
        "surname": "Иванов",
        "exams": ["Информатика", "ЭЭиС", "Web"],
        "marks": [4, 3, 5]
    },
    {
        "name": "Иван",
        "surname": "Петров",
        "exams": ["История", "АИГ", "КТП"],
        "marks": [4, 4, 4]
    },
    {
        "name": "Кирилл",
        "surname": "Смирнов",
        "exams": ["Философия", "ИС", "КТП"],
        "marks": [5, 5, 5]
    },
    {
        "name": "Анна",
        "surname": "Сидорова",
        "exams": ["Информатика", "Web", "ОБЖ"],
        "marks": [5, 4, 5]
    },
    {
        "name": "Елена",
        "surname": "Попова",
        "exams": ["История", "Философия", "ИС"],
        "marks": [3, 3, 4]
    }
]

def print_students(students):
    """Функция вывода списка студентов (из методички)"""
    print(u"Имя".ljust(15), u"Фамилия".ljust(10), u"Экзамены".ljust(30), u"Оценки".ljust(20))
    for student in students:
        print(student["name"].ljust(15), 
              student["surname"].ljust(10), 
              str(student["exams"]).ljust(30), 
              str(student["marks"]).ljust(20))

def filter_students_by_mark(students):
    try:
        # Запрашиваем балл у пользователя
        target_mark = float(input("Введите минимальный средний балл для фильтрации: "))
    except ValueError:
        print("Ошибка: нужно ввести число!")
        return

    filtered_students = []
    
    for student in students:
        # Считаем средний балл студента
        marks = student["marks"]
        average_mark = sum(marks) / len(marks)
        
        # Если средний балл больше заданного, добавляем в новый список
        if average_mark > target_mark:
            filtered_students.append(student)
            
    # Выводим результат
    if filtered_students:
        print(f"\nСтуденты со средним баллом выше {target_mark}:")
        print_students(filtered_students)
    else:
        print(f"\nНет студентов со средним баллом выше {target_mark}")

# Запуск программы
if __name__ == "__main__":
    print("--- Все студенты ---")
    print_students(groupmates)
    print("\n")
    # Вызов функции из задания
    filter_students_by_mark(groupmates)