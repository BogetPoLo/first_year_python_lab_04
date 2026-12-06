def merge(initial_list: list[int]) -> list[int]:
    """Сортировка слиянием
    Args:
        список чисел
    Returns:
        отсортированный список
    Raises:
        TypeError - если в списке есть не толька числа"""

    if not all([type(item) is int for item in initial_list]):
        raise TypeError("Поддерживаются только числа")

    if len(initial_list) <= 1:
        return initial_list

    middle: int = len(initial_list) // 2
    left_l: list[int] = merge(initial_list[:middle])
    right_l: list[int] = merge(initial_list[middle:])

    result: list[int] = []
    i: int = 0
    j: int = 0

    while i < len(left_l) and j < len(right_l):
        if left_l[i] <= right_l[j]:
            result.append(left_l[i])
            i += 1
        else:
            result.append(right_l[j])
            j += 1

    result += left_l[i:]
    result += right_l[j:]

    return result


def selection(initial_list: list[int]) -> list[int]:
    """Сортировка выбором
    Args:
        список чисел
    Returns:
        отсортированный список
    Raises:
        TypeError - если в списке есть не толька числа"""

    if not all([type(item) is int for item in initial_list]):
        raise TypeError("Поддерживаются только числа")

    new_list = initial_list.copy()

    for i in range(len(new_list)):
        min_ind: int = i
        for j in range(min_ind + 1, len(new_list)):
            if new_list[min_ind] > new_list[j]:
                min_ind = j

        new_list[i], new_list[min_ind] = new_list[min_ind], new_list[i]

    return new_list