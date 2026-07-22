import time
tasks = []

while True:
    action = input("\n1. Дабавить 2. Показать 3. Выйти:")
    if action == "1":
        task = input("Видите задачу: ")
        tasks.append(task)
        print("Сохронение задачи...")
        time.sleep(1)
        print("Задача успешно добавлена!")

    elif action == "2":
        if not tasks:
            print("список дел пуст.")
            time.sleep(1)
            continue

        print("\n=== ПОДГАТОВКА СПИСКА ДЕЛ ===")
        for index, task in enumerate(tasks, 1):
            print(f"загрузка пункта {index}...")
            time.sleep(1.5)
            print(f"{index}. {task}")
        print("====================")
        time.sleep(1)
    elif action == "3":
        print("Выход из программы...")
        time.sleep(1)
        print("Пока! хорошего дня")
        break
    else:
        print("Неверный выбор. Папробуйте снова.")
        time.sleep(1)