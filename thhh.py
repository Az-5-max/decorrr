import os
from datetime import datetime


def logger(old_function):
    def new_function(*args, **kwargs):
        with open('main.log', 'a', encoding='utf-8') as f:
            date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            f.write(f'Дата: {date}\n')
            f.write(f'Функция: {old_function.__name__}\n')
            f.write(f'Аргументы: {args}, {kwargs}\n')
            result = old_function(*args, **kwargs)
            f.write(f'Результат: {result}\n')
            f.write('-' * 50 + '\n')
        return result

    return new_function


@logger
def flat_generator(list_of_lists):
    for sublist in list_of_lists:
        for item in sublist:
            yield item


if __name__ == '__main__':
    list1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    result = list(flat_generator(list1))
    print(f"Результат: {result}")
