"""Простой калькулятор с базовыми функциями."""

def add(arg1, arg2):
    """Возвращает сумму двух аргументов arg1 и arg2."""
    return arg1 + arg2


def subtraction(arg1, arg2):
    """Возвращает разницу двух аргументов arg1 и arg2."""
    return arg1 - arg2


def multiply(arg1, arg2):
    """Возвращает произведение двух аргументов arg1 и arg2."""
    return arg1 * arg2


def divide(arg1, arg2):
    """Возвращает результат деления двух аргументов arg1 и arg2. Если второй аргумент равен нулю то None."""
    if arg2 == 0:
        return None
    return arg1 / arg2


def power(arg1, arg2):
    """Возвращает аргумент arg1 возведённый в степень arg2."""
    return arg1**arg2
