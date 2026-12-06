import typer

from typing import Annotated
from sys import stdout

from typing_extensions import Literal
from collections.abc import Callable

from algo_package.gcd import gcd_recursively, gcd_iterative
from algo_package.all_sorting import merge, selection
from algo_package.struct import StructQueue
from algo_package.errors import RequiredArgumentIsMissing, GCDRecursionError
from algo_package.benchmark import benchmark_func
from algo_package.random_number_generators import (random_nums, sorted_random_nums, revers_sorted_random_nums,
                                                   almost_sorted_random_nums, duplicates_random_nums)

app = typer.Typer()


@app.callback()
def main() -> None:
    pass


@app.command()
def gcd(
        type_processing: Annotated[
            Literal["iter", "rec"],
            typer.Option("--type-processing", help="Выбор типа обработки итеративным или рекурсивным"),
        ],
        num_one: Annotated[
            int,
            typer.Argument(help="Первое число")
        ],
        num_two: Annotated[
            int,
            typer.Argument(help="Второе число")
        ]
) -> None:
    """Команда вызывает функцию НОД
    Args:
        --type-processing - выбор нахождения НОД
        num_one, num_two - целый числа у которых нужно найти НОД"""
    all_command: dict[str, Callable[[int, int], int]] = {
        "iter": lambda num_one, num_two: gcd_iterative(num_one, num_two),
        "rec": lambda num_one, num_two: gcd_recursively(num_one, num_two)
    }

    try:
        result: str = str(all_command[type_processing](num_one, num_two))
    except RecursionError:
        raise GCDRecursionError("Превышена глубина рекурсии при вычислении НОД")
    stdout.write(result)


@app.command(context_settings={"ignore_unknown_options": True})
def my_sorted(
        type_sort: Annotated[
            Literal["selection", "merge"],
            typer.Option("--type-sort", help="Выбор тип сортировки"),
        ],
        list_num: Annotated[
            list[int],
            typer.Argument(help="Цифры через пробел")
        ]
) -> None:
     """Команда сортирует список цифр
     Args:
         type_sort - тип сортировки
         list_num - список с цифрами
     """

     all_command: dict[str, Callable[[list[int]], list[int]]] = {
         "selection": lambda list_num: selection(list_num),
         "merge": lambda list_num: merge(list_num)
     }
     result_list_nums: str = " ".join(map(str, all_command[type_sort](list_num)))
     stdout.write(result_list_nums)


@app.command()
def queue_structures(
        action: Annotated[
            Literal["add", "del", "give-item", "len", "bool"],
            typer.Option("--action", help="Выбор команды для очереди"),
        ],
        data: Annotated[
            str | None,
            typer.Argument(help="Данные если нужны")
        ] = None
) -> None:
    if action is None:
        raise RequiredArgumentIsMissing("Нет --action ...")

    obj: StructQueue = StructQueue("queue.json")

    all_command = {
        "add": lambda data: obj.__add__(data),
        "del": lambda *_: obj.dell_item(),
        "give-item": lambda *_: obj.give_item(),
        "len": lambda *_: len(obj),
        "bool": lambda *_: bool(obj)
    }

    result: str | bool | int = all_command[action](data)
    obj.write_file("queue.json", {"queue": obj.queue})

    stdout.write(str(result))


@app.command()
def set_generators(
        type_random_list: Annotated[
            Literal["random", "sorted", "revers", "almost", "duplicates"],
            typer.Option("--type-random-list", help="Выбор типа случайного набора чисел")
        ],
        size: Annotated[
            int,
            typer.Argument(help="Размер списка")
        ],
        seed: Annotated[
            int | None,
            typer.Argument(help="Каким будет seed")
        ]
) -> None:
    all_command = {
        "random": lambda size, seed: random_nums(size, seed),
        "sorted": lambda size, seed: sorted_random_nums(size, seed),
        "revers": lambda size, seed: revers_sorted_random_nums(size, seed),
        "almost": lambda size, seed: almost_sorted_random_nums(size, seed),
        "duplicates": lambda size, seed: duplicates_random_nums(size, seed)
    }

    random_list_nums: str = " ".join(map(str, all_command[type_random_list](size, seed)))
    stdout.write(random_list_nums)


@app.command()
def analyze_sorted_func() -> None:
    benchmark_func()


if __name__ == "__main__":
    app()