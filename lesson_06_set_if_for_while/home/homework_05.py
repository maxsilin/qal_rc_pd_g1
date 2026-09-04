# Вправа 1: Проста математика
print("\n=== ВПРАВА 1: Калькулятор ===")
print("Створіть простий калькулятор для двох чисел і двох дій")
print("Підтримувані операції: +, -")

num1 = float(input("Введіть перше число: "))
operation = input("Введіть операцію (+, -): ")
num2 = float(input("Введіть друге число: "))

if operation == "+":
    result = num1 + num2
    print(f"Результат: {num1} + {num2} = {result}")
elif operation == "-":
    result = num1 - num2
    print(f"Результат: {num1} - {num2} = {result}")
else:
    print("Непідтримувана операція!")


# Вправа 2: Перевірка паролю
print("\n=== ВПРАВА 2: Перевірка паролю ===")
print("Створіть систему перевірки паролю")
print("Пароль повинен містити принаймні 8 символів")

password = input("Введіть пароль: ")

if len(password) >= 8:
    print("Пароль прийнято!")
else:
    print("Помилка: Пароль повинен містити принаймні 8 символів!")


# Вправа 3: Визначення високосного року
print("\n=== ВПРАВА 3: Високосний рік ===")
print("Рік є високосним, якщо:")
print("- Ділиться на 4 І не ділиться на 100")
print("- АБО ділиться на 400")

year = int(input("Введіть рік: "))

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} рік є високосним.")
else:
    print(f"{year} рік не є високосним.")


# Вправа 4: Лічильник голосних
print("\n=== ВПРАВА 4: Лічильник голосних ===")
print("Підрахуйте кількість голосних у рядку")

text = input("Введіть текст: ").lower()
vowels = "аеиіїоуюя"
count = 0

for char in text:
    if char in vowels:
        count += 1

print(f"Кількість голосних: {count}")


# Вправа 5: Гра 
print("\n=== ВПРАВА 5: Гра ===")

alien_color = "green"  # Можна змінити на 'yellow' або 'red'

if alien_color == "green":
    print("Гравець щойно заробив 5 балів!")
elif alien_color == "yellow":
    print("Гравець щойно заробив 10 балів!")
elif alien_color == "red":
    print("Гравець щойно заробив 15 балів!")


# Вправа 6: Піцерія *
print("\n=== ВПРАВА 6: Начинки для піци (pizza_topping) ===")

while True:
    topping = input("Введіть начинку для піци (або 'quit' для завершення): ").strip()
    if topping.lower() == "quit":
        print("Дякуємо! Ваше замовлення формується.")
        break
    print(f"Ми додамо {topping} до вашої піци!")


# Вправа 7: Зворотний порядок цифр
print("\n=== ВПРАВА 7: Зворотний порядок ===")
print("Виведіть цифри числа у зворотному порядку")

number_str = input("Введіть число: ")

# Варіант 1: Через зріз рядка
reversed_str = number_str[::-1]
print(f"Число у зворотному порядку: {reversed_str}")


# Вправа 8: Пошук максимального числа
print("\n=== ВПРАВА 8: Пошук максимального ===")
print("Знайдіть найбільше число серед введених")
print("Введіть 0 для завершення")

max_num = None

while True:
    val = float(input("Введіть число: "))
    if val == 0:
        break
    if max_num is None or val > max_num:
        max_num = val

if max_num is not None:
    print(f"Найбільше число: {max_num}")
else:
    print("Ви не ввели жодного числа, крім 0.")


# Вправа 9: Виключення зі списку
print("\n=== ВПРАВА 9: Виключення зі списку ===")

fruits = ["apple", "banana", "orange", "grape", "mango"]

for fruit in fruits:
    if fruit == "orange":
        continue
    print(fruit)


# Вправа 10: Вираз в один рядок
print("\n=== ВПРАВА 10: Вираз з умовою в один рядок ===")

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# List comprehension: квадрат x тільки якщо x парне (x % 2 == 0)
result = [x**2 for x in numbers if x % 2 == 0]
print(result)  # [4, 16, 36, 64, 100]