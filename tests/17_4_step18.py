""" 
Лог-файл 📝🌶️
Вам доступен текстовый файл с информацией о времени входа пользователя в систему и выхода из нее. 
Каждая строка файла записана в следующем формате:

<имя пользователя>, <время входа>, <время выхода>
                  
где время указано в формате hh:mm.

Напишите функцию write_long_session_users(), 
которая принимает название файла с информацией о времени входа пользователя в систему и выхода из нее, 
создает файл output.txt и выводит в него имена всех пользователей (не меняя порядка следования), 
которые были в сети не менее часа.

Примечание 1. 
Считайте, что исполняемая программа и указанный файл находятся в одной папке.

Примечание 2. 
Гарантируется, что в текстовом файле имена пользователей не повторяются.
"""


def write_long_session_users(file_name):
    with open(file_name, 'r', encoding='utf-8') as f_in, \
            open('output.txt', 'w', encoding='utf-8') as f_out:

        for line in f_in:
            line = line.strip()
            if not line:
                continue

            name, t_in, t_out = line.split(', ')
            h1, m1 = map(int, t_in.split(':'))
            h2, m2 = map(int, t_out.split(':'))

            start = h1 * 60 + m1
            end = h2 * 60 + m2

            # если сессия перешла через полночь
            duration = end - start
            if duration < 0:
                duration += 24 * 60

            if duration >= 60:
                print(name, file=f_out)


write_long_session_users('logfile1.txt')
