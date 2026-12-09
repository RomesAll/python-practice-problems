"""
Кратчайшее расстояние

В этой задаче вам предстоит найти кратчайшее расстояние между определёнными элементами в списке.

    Эта задача взята из собеседования на позицию Data Engineer в Яндекс.

Задача

Напишите функцию shortest_distance(elements), которая находит кратчайшее расстояние между элементами "X" и "Y"
из всех возможных комбинаций пар.

Расстояние между элементами — это разница их позиций в списке. Например, в списке ["X", "O", "Y"]
 между "X" и "Y" равно 2.
Параметры

    elements — список строк, например "X", "O", "Y". Могут встречаться и другие строки — они не влияют на ответ.

Возвращаемое значение

Одно число — минимальное расстояние между "X" и "Y". Если в списке отсутствует хотя бы один из элементов "X" или "Y", верните None.
"""


def shortest_distance(elements):
    # Ваш код здесь
    if not ('X' in elements and 'Y' in elements):
        return None

    min_path = float('inf')
    last_pos = None

    for i, elem in enumerate(elements):
        if elem not in ['X', 'Y']:
            continue
        if last_pos is not None and elements[last_pos] != elem:
            min_path = min(min_path, i - last_pos)
        last_pos = i
    return min_path

def shortest_distance(elements):
    # Ваш код здесь
    if not ('X' in elements and 'Y' in elements):
        return None

    p1 = 0
    p2 = 1
    len_elements = len(elements)

    min_path = 9999999
    c_path = 1

    while p2 <= len_elements - 1:

        if elements[p1] not in ['X', 'Y']:
            p1 += 1
            p2 += 1
            continue

        if elements[p2] not in ['X', 'Y']:
            c_path += 1
            p2 += 1
            continue

        if elements[p1] != elements[p2]:
            min_path = min(min_path, c_path)

        p1 = p2
        p2 += 1
        c_path = 1

    return min_path