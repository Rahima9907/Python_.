import calendar
import time
from datetime import datetime
calendar.setfirstweekday(calendar.MONDAY)

while True:
    print("\n === ИНТЕРАКТИВНЫЙ КАЛЕНДАРЬ ===")
    print("1. Показать текущий месяц")
    print("2. Посмотреть любой другой месяц/год")
    print("3. Выйти")

    action = input("Выберите действие: ")

    if action == "1":
        now = datetime.now()
        current_year = now.year
        current_month = now.month

        print("\n Получение текущей даты...")
        time.sleep(1)
        print(f"\n--- Календарь на {current_month:02d}.{current_year} ---")
        print(calendar.month(current_year, current_month))
        print("---------------------------------")
        input("Нажмите Enter, чтобы вернуться в меню...")
    elif action == "2":
        try:
            year = int(input("Введите год (например, 2026): "))
            month = int(input("Введите номер месяца (1-12): "))
            if 1 <= month <= 12:
                print(" Генерация календаря...")
                time.sleep(1)
            print(calendar.month(year, month))
        except ValueError:
            print("Ошибка: вводите только числа!")
    elif action == "3":
        print("Выход из программы...")
        break


