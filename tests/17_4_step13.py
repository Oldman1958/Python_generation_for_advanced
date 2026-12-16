""" 
Случайные числа 🎲
Напишите функцию write_random_numbers(),
которая принимает целое число n и записывает в текстовый файл random.txt 
n случайных целых чисел в диапазоне от 111 до 777 (включительно), каждое на отдельной строке.

Примечание 1. 
Считайте, что исполняемая программа и указанный файл находятся в одной папке.

Примечание 2. 
Для генерации случайных чисел используйте модуль random.
"""


def write_random_numbers(n):
    from random import randint as r
    res = [r(111, 778) for num in range(n)]
    with open("random.txt", 'w', encoding='utf-8') as f:
        for x in res:
            print(x, file=f)   
    


write_random_numbers(10)
