"""
Задание 1.
Математические функции: факториал, поиск максимума из трех (принимает кортеж), 
расчет площади прямоугольного треугольника.
"""

def get_factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

def get_max_from_tuple(numbers_tuple):
    return max(numbers_tuple)

def get_triangle_area(a, b):
    return 0.5 * a * b

"""
Задание 2.
Функция для генерации текста с адресом суда (шапка документа).
Использует f-string и данные из словаря.
"""

# Справочник судов (согласно кодам из номеров дел)
COURTS_DATA = {
    "А40": {"name": "В Арбитражный суд города Москвы", "address": "115225, г. Москва, ул. Б. Тульская, 17"},
    "А56": {"name": "В Арбитражный суд города Санкт-Петербурга", "address": "191124, г. Санкт-Петербург, ул. Смольного, 6"}
}

def generate_court_header(defendant_data, case_number):
    # Определяем код суда из номера дела (первые три знака, например А40)
    court_code = case_number.split('-')[0]
    court = COURTS_DATA.get(court_code, {"name": "В арбитражный суд", "address": "Адрес не найден"})
    
    # Твои данные (Истец)
    my_name = "Чукин Дмитрий"
    my_inn = "123456789012"
    my_address = "г. Москва, ул. Академика Сахарова, 1"

    header = f"""
{court['name']}
Адрес: {court['address']}

Истец: {my_name}
ИНН {my_inn}
Адрес: {my_address}

Ответчик: {defendant_data['name']}
ИНН {defendant_data['inn']} ОГРН {defendant_data['ogrn']}
Адрес: {defendant_data['address']}

Номер дела {case_number}
--------------------------------------------
"""
    return header

"""
Задание 3.
Функция для массовой генерации шапок из списка словарей.
"""

def generate_all_headers(defendants_list):
    for defendant in defendants_list:
        # Вызываем первую функцию для каждого ответчика
        result = generate_court_header(defendant['data'], defendant['case'])
        print(result)

# Пример данных для проверки
defendants = [
    {
        "case": "А40-123456/2023",
        "data": {
            "name": 'ООО "Кооператив Озеро"',
            "inn": "1231231231",
            "ogrn": "123124129312941",
            "address": "123534, г. Москва, ул. Красивых молдавских партизан, 69"
        }
    },
    {
        "case": "А56-789012/2023",
        "data": {
            "name": 'ПАО "Северные Просторы"',
            "inn": "7700112233",
            "ogrn": "5055055055055",
            "address": "190000, г. Санкт-Петербург, Невский пр-т, 1"
        }
    }
]

# Запуск демонстрации
if __name__ == "__main__":
    print("--- Математические вычисления ---")
    print(f"Факториал 5: {get_factorial(5)}")
    print(f"Максимум из (10, 50, 30): {get_max_from_tuple((10, 50, 30))}")
    print(f"Площадь треугольника (3 и 4): {get_triangle_area(3, 4)}")
    
    print("\n--- Генерация судебных шапок ---")
    generate_all_headers(defendants)
