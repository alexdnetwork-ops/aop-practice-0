
# Завдання 1. Знаходимо суму цифр числа

def digits_and_logic():
    n = 479

    # Отримуємо окремо сотні, десятки та одиниці
    hundreds = n // 100
    tens = (n // 10) % 10
    units = n % 10

    # Додаємо всі цифри
    digit_sum = hundreds + tens + units

    # Перевіряємо, чи сума парна і більша за 10
    is_valid = digit_sum % 2 == 0 and digit_sum > 10

    print(f"Завдання 1: n = {n}, сума = {digit_sum}, is_valid = {is_valid}")


# Завдання 2. Рахуємо кількість студентів, які склали тест

def count_passed(scores):
    count = 0

    # Перебираємо всі бали зі списку
    for score in scores:

        # Пропускаємо неправильні бали
        if score < 0 or score > 100:
            continue

        # Якщо бал 60 або більше, додаємо 1
        if score >= 60:
            count += 1

    return count


# Перевіряємо роботу функції
def test_scores():
    assert count_passed([95, 55, 105, 74, -5, 60]) == 3
    assert count_passed([]) == 0

    scores = [95, 55, 105, 74, -5, 60]
    result = count_passed(scores)

    print(f"Завдання 2: count_passed({scores}) = {result}")


# Завдання 3. Створюємо клас Student

class Student:

    # Зберігаємо ім'я та оцінку студента
    def __init__(self, name, score):
        self.name = name
        self.score = score

    # Перевіряємо, чи склав студент тест
    def is_passed(self):
        return self.score >= 60

    # Повертаємо ім'я та оцінку у вигляді рядка
    def __str__(self):
        return f"{self.name}: {self.score}"


# Створюємо студента та виводимо результат
def student_class():
    student = Student("Олена", 85)

    print(f"Завдання 3: {student} | {student.is_passed()}")


# Запускаємо всі три завдання
if __name__ == '__main__':
    digits_and_logic()
    test_scores()
    student_class()
