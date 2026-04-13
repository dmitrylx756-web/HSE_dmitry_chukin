"""
Задание 1.
Поработайте с переменными, создайте несколько, выведите на экран. 
Запросите у пользователя некоторые числа и строки и сохраните в переменные, 
а затем выведите на экран. Используйте функции input(), print() и id().
"""

# [span_2](start_span)[span_3](start_span)Создание и вывод переменных[span_2](end_span)[span_3](end_span)
course_name = "Наука о данных для юристов"
lesson_id = 1
print(course_name, lesson_id)

# [span_4](start_span)Ввод данных пользователем[span_4](end_span)
user_city = input("Введите ваш город: ")
user_rating = input("Введите вашу оценку курсу (от 1 до 10): ")
print(f"Город: {user_city}, Оценка: {user_rating}")

# [span_5](start_span)Демонстрация id()[span_5](end_span)
simple_list = [10, 20]
print(f"ID до изменения: {id(simple_list)}")
simple_list.append(30)
print(f"ID после изменения: {id(simple_list)}")

"""
Задание 2.
Пользователь вводит время в секундах. Рассчитайте время и сохраните отдельно 
в каждую переменную количество часов, минут и секунд. Выведите их.
Используется проверка .isdigit().
"""

seconds_input = input("Введите количество секунд: ")

# [span_6](start_span)Проверка на число и расчеты[span_6](end_span)
if seconds_input.isdigit():
    total_sec = int(seconds_input)
    
    hours = total_sec // 3600
    minutes = (total_sec % 3600) // 60
    seconds = total_sec % 60
    
    # [span_7](start_span)[span_8](start_span)Вывод рассчитанных данных[span_7](end_span)[span_8](end_span)
    print(f"Часов: {hours}")
    print(f"Минут: {minutes}")
    print(f"Секунд: {seconds}")
else:
    print("Ошибка: введите целое число.")

"""
Задание 3.
Запросите у пользователя число n (от 1 до 9). Найдите сумму чисел n + nn + nnn.
Например: 3 + 33 + 333 = 369.
"""

n_val = input("Введите число n (от 1 до 9): ")

# [span_9](start_span)[span_10](start_span)Реализация суммы n+nn+nnn[span_9](end_span)[span_10](end_span)
if n_val.isdigit():
    # Формируем nn и nnn через повторение строки
    nn = n_val + n_val
    nnn = n_val + n_val + n_val
    
    # Преобразуем в числа и складываем
    total_sum = int(n_val) + int(nn) + int(nnn)
    print(f"Сумма {n_val} + {nn} + {nnn} = {total_sum}")
else:
    print("Ошибка: введите цифру.")
