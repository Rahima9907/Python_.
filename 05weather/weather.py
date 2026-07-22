import time
import requests

# Список городов Кыргызстана с координатами
# Список городов Кыргызстана с координатами
CITIES = {
    "1": {"name": "Бишкек", "lat": 42.8746, "lon": 74.5698},
    "2": {"name": "Ош", "lat": 40.5140, "lon": 72.8161},
    "3": {"name": "Джалал-Абад", "lat": 40.9333, "lon": 73.0000},
    "4": {"name": "Баткен", "lat": 40.0539, "lon": 70.8125},  # Было: Каракол
    "5": {"name": "Нарын", "lat": 41.4287, "lon": 75.9911}
}


def get_weather_desc(code):
    """Декодирует погодный код WMO в текст"""
    codes = {
        0: "Ясно", 1: "Преимущественно ясно", 2: "Переменная облачность", 3: "Пасмурно",
        45: "Туман", 48: "Осаждающийся туман",
        51: "Морось легкая", 53: "Морось умеренная", 55: "Морось плотная",
        61: "Небольшой дождь", 63: "Умеренный дождь", 65: "Сильный дождь",
        71: "Небольшой снегопад", 73: "Умеренный снегопад", 75: "Сильный снегопад",
        80: "Слабый ливень", 81: "Сильный ливень", 85: "Слабый снегопад", 86: "Сильный снегопад",
        95: "Гроза"
    }
    return codes.get(code, "Неизвестные погодные условия")


while True:
    print("\n=== ПОГОДА В КЫРГЫЗСТАНЕ ===")
    for key, city in CITIES.items():
        print(f"[{key}]. {city['name']}")
    print(". Ввести другие координаты вручную")
    print(". Выйти")

    choice = input("\nВыберите город или действие: ").strip()

    if choice in CITIES:
        city_name = CITIES[choice]["name"]
        lat = CITIES[choice]["lat"]
        lon = CITIES[choice]["lon"]
    elif choice == "6":
        city_name = "Пользовательское местоположение"
        try:
            lat = float(input("Введите широту (например, 42.3): "))
            lon = float(input("Введите долготу (например, 74.2): "))
        except ValueError:
            print("Ошибка: Вводите координаты в виде чисел с точкой!")
            time.sleep(1.5)
            continue
    elif choice == "7":
        print("Закрытие погодного приложения...")
        time.sleep(1)
        break
    else:
        print("Неверный ввод, попробуйте снова.")
        time.sleep(1)
        continue

    print(f"\nЗапрос данных для: {city_name}...")
    time.sleep(1)

    # Формируем URL для Open-Meteo API
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"

    try:
        # Делаем запрос ТОЛЬКО ОДИН РАЗ через requests
        response = requests.get(url, timeout=5)
        response.raise_for_status()  # Вызовет ошибку, если статус не 200

        data = response.json()

        # Структура ответа Open-Meteo: data['current_weather']
        current = data.get("current_weather")

        if not current:
            print("Ошибка: Не удалось найти данные о текущей погоде в ответе сервера.")
            continue

        temp = current["temperature"]
        wind_speed = current["windspeed"]
        weather_code = current["weathercode"]
        weather_text = get_weather_desc(weather_code)

        print(f"\n Погода в г. {city_name}:")
        print("------------------------")
        print(f"Состояние: {weather_text}")
        print(f"Температура: {temp} °C")
        print(f"Скорость ветра: {wind_speed} км/ч")
        print("------------------------")

    except requests.exceptions.ConnectionError:
        print("Ошибка сети: проверьте подключение к интернету.")
    except requests.exceptions.Timeout:
        print("Ошибка: сервер слишком долго не отвечал.")
    except requests.exceptions.HTTPError as err:
        print(f"Ошибка HTTP: {err}")
    except ValueError:
        print("Ошибка: не удалось распарсить JSON ответ.")
    except KeyError as e:
        print(f"Ошибка структуры данных: отсутствует поле {e} в ответе API.")

    input("\nНажмите Enter, чтобы вернуться в меню...")
