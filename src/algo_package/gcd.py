def gcd_recursively(num_one: int, num_two: int) -> int:
    """Рекурсивный поиск НОД"""
    if type(num_one) is not int or type(num_two) is not int:
        raise TypeError("Аргументы должны быть числами")

    num_one = abs(num_one)
    num_two = abs(num_two)

    if num_two == 0:
        return num_one
    return gcd_recursively(num_two, num_one % num_two)


def gcd_iterative(num_one: int, num_two: int) -> int:
    """Итеративный поиск НОД"""
    if type(num_one) is not int or type(num_two) is not int:
        raise TypeError("Аргументы должны быть числами")

    num_one = abs(num_one)
    num_two = abs(num_two)

    while num_two != 0:
        num_one, num_two = num_two, num_one % num_two
    return num_one