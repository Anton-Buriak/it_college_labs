# ==========================================
# ЛАБОРАТОРНА РОБОТА №4: Основи Python
# ==========================================

# Пункт 1: Типи даних
a = "змінна з текстом"
a1 = 'a'
b = 1  # числова змінна
b1 = 1.1 
c = ["a", 1, 1.25, "Слово", a]  # List
d = {"a": "Слово", "b": 1, "key": b}  # Dict
e = ("a", a)  # Tuple
print("1. Типи даних створено успішно!")

# Пункт 2: Константи та зарезервовані слова
print("2. Константи:", True, False)
import keyword
print("Кількість ключових слів Python:", len(keyword.kwlist))

# Пункт 3: Вбудовані функції
print("3. Вбудовані функції:")
print("Модуль числа abs(-12.5):", abs(-12.5))
print("Максимальне значення max(5, 12, 3):", max(5, 12, 3))

# Пункт 4: Цикли
print("4. Приклад циклу:")
letters = ["a", "b", "c"]
for i in range(len(letters)):
    print(f"На позиції {i} знаходиться буква {letters[i]}")

# Пункт 5: Розгалуження
print("5. Приклад розгалуження:")
from random import randint
A = randint(0, 1)
print(f"Значить А={A}" if A else f"Але може бути що А={A}")

# Пункт 6: Обробка помилок
print("6. Обробка помилок (try-except):")
A_val = 0
try:
    print("Ділення на ноль:", 10 / A_val)
except Exception as err:
    print("Перехоплена помилка:", err)
finally:
    print("Блок finally виконано!")

# Пункт 7: Лямбда-функції
print("7. Лямбда-функція:")
this_is_lambda = lambda name, age: f'Мене звати {name}, мені {age} років'
print(this_is_lambda('Антон', 18))