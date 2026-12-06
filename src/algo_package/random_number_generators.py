from random import Random


def validate_data(size: int, seed: int | None) -> None:
    """Валидирует данные"""

    if type(size) is not int or (type(seed) is not int and type(seed) is not None):
        raise TypeError("Должны быть числами size и seed")
    if size < 0:
        raise ValueError("size не может быть отрицательным")


def random_nums(size: int, seed: int | None = None) -> list[int]:
    """Случайный набор цифр"""

    validate_data(size, seed)

    gen_seed: Random = Random(seed)
    return [gen_seed.randint(-size, size) for _ in range(size)]


def sorted_random_nums(size: int, seed: int | None = None) -> list[int]:
    """Отсортированный случайный набор цифр"""

    validate_data(size, seed)

    return sorted(random_nums(size, seed))


def revers_sorted_random_nums(size: int, seed: int | None = None) -> list[int]:
    """Отсортированный случайный набор цифр в обратном порядке"""

    validate_data(size, seed)

    return sorted(random_nums(size, seed), reverse=True)


def almost_sorted_random_nums(size: int, seed: int | None = None) -> list[int]:
    """Почти отсортированный случайный набор цифр"""

    validate_data(size, seed)

    gen_seed: Random = Random(seed)
    list_nums: list[int] = sorted([gen_seed.randint(-size, size) for _ in range(size)])

    if size < 2:
        return list_nums

    i: int
    j: int
    for _ in range(gen_seed.randint(1, max(1, size // 5))):
        i, j = gen_seed.sample(range(size), 2)
        list_nums[i], list_nums[j] = list_nums[j], list_nums[i]

    return list_nums


def duplicates_random_nums(size: int, seed: int | None = None) -> list[int]:
    """Случайный набор цифр с большим количеством дубликатов"""

    validate_data(size, seed)

    get_seed: Random = Random(seed)
    list_nums: list[int] = []

    while size > 0:
        new_size_nums: int = get_seed.randint(1, size)
        random_num: int = get_seed.randint(-size, size)
        list_nums += [random_num for _ in range(new_size_nums)]

        size -= new_size_nums

    get_seed.shuffle(list_nums)

    return list_nums