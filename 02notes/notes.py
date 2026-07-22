import os
import time

while True:
    print("\n=== МЕНЕДЖЕР ЗАМЕТОК ===")
    action = input("1. Создать заметку\n2. Читать заметку\n3. Выйти\nВыберите действие: ")

    if action == "1":
        title = input("Ввидите название заметки: ") + ".txt"
        content = input("Ввидите текст заметки:\n")

        print("Сохранение файла на диск...")
        time.sleep(1.5)
        with open(title, "w",encoding="utf-8") as f:
            f.write(content)
        print(f"Заметка '{title}' успешно создана!")
        time.sleep(1)
    elif action == "2":
        title = input("Какую заметку хотите открыть (Ввидите название): ") + ".txt"
        print("Поиск файла...")
        time.sleep(1)

        if os.path.exists(title):
            print("Чтение данных...")
            time.sleep(1)
            print("\n--- ТЕКСТ ЗАМЕТКИ ---")
            with open(title, "r",encoding="utf-8") as f:
                print(f.read())
            print("------------------------------")
            time.sleep(4)
        else:
            print("Ошибка: Такой заметки не существует.")
            time.sleep(2)
    elif action == "3":
        print("Закрытие менеджера заметок...")
        time.sleep(2)
        break
    else:
        print("Неверный ввод, попробуйте снова.")
        time.sleep(1)