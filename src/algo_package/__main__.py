from tempfile import TemporaryDirectory

from algo_package.gcd import gcd_recursively, gcd_iterative
from algo_package.all_sorting import selection, merge
from algo_package.struct import StructQueue
from algo_package.errors import ErrorDellElement
from algo_package.random_number_generators import (random_nums, sorted_random_nums, revers_sorted_random_nums,
                                                   almost_sorted_random_nums, duplicates_random_nums)
from algo_package.benchmark import benchmark_func


def main() -> None:
    print("НОД")
    print("Итеративный: ", gcd_iterative(48, 18))
    print("Рекурсивный: ", gcd_recursively(48, 18))

    print("\nСортировки")
    nums = [3, 1, 0, 0, -52, 67]
    print("Исходный список: ", nums)
    print("Выбором: ", selection(nums))
    print("Слиянием: ", merge(nums))
    print("Исходный список после сортировок: ", nums)

    print("\nГенераторы наборов")
    print("Случайный: ", random_nums(10, 67))
    print("Отсортированный: ", sorted_random_nums(10, 67))
    print("Обратный: ", revers_sorted_random_nums(10, 67))
    print("Почти отсортированный: ", almost_sorted_random_nums(10, 67))
    print("С дубликатами: ", duplicates_random_nums(20, 67))

    print("\nОчередь")

    queue: StructQueue = StructQueue()

    print("Пустая очередь: ", bool(queue))
    print(queue + "первый")
    print(queue + "второй")
    print("Количество элементов: ", len(queue))
    print("Есть элементы: ", bool(queue))
    print(queue.give_item())
    print(queue.dell_item())
    print(queue.give_item())
    print(queue.dell_item())

    try:
        queue.dell_item()
    except ErrorDellElement as error:
        print(error)

    try:
        queue.give_item()
    except IndexError as error:
        print(error)

    print("\nbenchmark")
    benchmark_func()


if __name__ == "__main__":
    main()