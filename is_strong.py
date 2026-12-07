"""
Проверка надёжного пароля

Вам дан пароль в виде строки. Нужно проверить, является ли он надёжным.
Задача

Напишите функцию is_strong(password), которая возвращает True, если пароль удовлетворяет всем правилам ниже, и False иначе.
Правила надёжного пароля

    Длина — не меньше 8 символов.
    Содержит хотя бы одну заглавную латинскую букву: A–Z.
    Содержит хотя бы одну строчную латинскую букву: a–z.
    Содержит хотя бы одну цифру: 0–9.
    Содержит хотя бы один специальный символ из набора: ! @ # $ % ^ & * ( ) - _ + =.
    Не содержит пробельных символов (пробел, таб, перенос строки и т. п.).

Если пароль нарушает хотя бы одно правило — он не считается надёжным.
"""

def is_strong(password):
    # Ваш код здесь
    if len(password) < 8:
        return False

    if ' ' in password or r'\n' in password:
        return False

    count_letters = 0
    count_upper_letters = 0
    count_num = 0
    count_spec_simbol = 0

    for char in password:
        if 'A' <= char <= 'Z':
            count_upper_letters += 1
        elif 'a' <= char <='z':
            count_letters += 1
        elif char in ['!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '-', '_', '+', '=']:
            count_spec_simbol += 1
        elif char.isdigit() and 0 <= int(char) <= 9:
            count_num += 1
    return all([count_letters, count_upper_letters, count_num, count_spec_simbol])