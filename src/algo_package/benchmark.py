from time import perf_counter
from sys import stdout
from math import log2

from algo_package.all_sorting import selection, merge
from algo_package.random_number_generators import (random_nums, sorted_random_nums, revers_sorted_random_nums,
                                                   almost_sorted_random_nums, duplicates_random_nums)


def benchmark_func() -> None:
    gen = {
        "random": random_nums,
        "sorted": sorted_random_nums,
        "revers": revers_sorted_random_nums,
        "almost": almost_sorted_random_nums,
        "duplicates": duplicates_random_nums
    }

    all_sort = {
        "selection": selection,
        "merge": merge
    }

    stdout.write(
        "| Генератор | Сортмровка | Размер | Ср. время | Ожидаемый рост |\n"
        "| --- | --- | --- | --- | --- |\n"
    )

    previous_size: dict[tuple[str, str], int] = {}

    for gen_name, gen_func in gen.items():
        for size in (100, 1_000, 10_000):
            nums: list[int] = gen_func(size, seed=67)
            sorted_nums: list[int] = sorted(nums)

            for sort_name, sort_func in all_sort.items():
                times: list[float] = []

                for _ in range(5):
                    new_list: list[int] = nums.copy()

                    start: float = perf_counter()
                    result: list[int] = sort_func(new_list)
                    end: float = perf_counter()

                    times.append(end - start)

                    assert result == sorted_nums
                    assert new_list == nums

                    del result

                mean_value: float = sum(times) / len(times) * 1000

                key: tuple[str, str] = (gen_name, sort_name)
                growth: float | int = 0

                if key in previous_size:
                    old_size: int = previous_size[key]

                    if sort_name == "selection":
                        growth = (size / old_size) ** 2
                    else:
                        growth = (size * log2(size) / (old_size * log2(old_size)))

                previous_size[key] = size

                stdout.write(
                    f"| {gen_name} | {sort_name} | "
                    f"{size} | {mean_value:.4f} | {growth:.2f}\n"
                )