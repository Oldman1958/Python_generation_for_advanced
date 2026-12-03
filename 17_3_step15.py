""" 
Имя + фамилия 🎲
Вам доступны текстовые файлы, содержащие либо имена, либо фамилии. 
В файлах каждое имя или фамилия расположены на отдельной строке.

Напишите функцию generate_name(), которая принимает два текстовых файла (первый – с именами, второй – с фамилиями), 
c помощью модуля random создает случайную пару <имя> <фамилия>, а затем возвращает ее в виде строки.

Примечание 1. 
Вызывать функцию generate_name() не нужно, требуется только реализовать ее.

Примечание 2. 
Приведенные ниже тесты – это лишь примеры ответа. Возможны и другие варианты выбора имен и фамилий.

Примечание 3. 
Считайте, что исполняемая программа и указанный файл находятся в одной папке.
"""

import random


def generate_name(file_first_names, file_last_names):
    with open(file_first_names, 'r', encoding='utf-8') as file:
        first_names = file.read().splitlines()

    with open(file_last_names, 'r', encoding='utf-8') as file:
        last_names = file.read().splitlines()

    return f'{random.choice(first_names)} {random.choice(last_names)}'


