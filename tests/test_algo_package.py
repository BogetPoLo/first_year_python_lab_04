import json
from pathlib import Path
from tempfile import TemporaryDirectory

import pytest

from algo_package.all_sorting import selection, merge
from algo_package.errors import ErrorDellElement
from algo_package.struct import StructQueue
from algo_package.random_number_generators import (random_nums, sorted_random_nums, revers_sorted_random_nums,
                                                   almost_sorted_random_nums, duplicates_random_nums)

def test_empty():
    assert selection([]) == []
    assert merge([]) == []


def test_sorted_and_reversed():
    for sort_func in (selection, merge):
        nums = [1, 2, 3]
        assert sort_func(nums) == [1, 2, 3]
        assert nums == [1, 2, 3]

        nums = [3, 2, 1]
        assert sort_func(nums) == [1, 2, 3]
        assert nums == [3, 2, 1]


def test_duplicates():
    for sort_func in (selection, merge):
        nums = [2, 2, 3, 3, 1]
        assert sort_func(nums) == [1, 2, 2, 3, 3]
        assert nums == [2, 2, 3, 3, 1]


def test_negative_nums():
    for sort_func in (selection, merge):
        nums = [-1, 4, -2, -8, 0]
        assert sort_func(nums) == [-8, -2, -1, 0, 4]
        assert nums == [-1, 4, -2, -8, 0]


def test_generator():
    gen = (random_nums, sorted_random_nums, revers_sorted_random_nums,
           almost_sorted_random_nums, duplicates_random_nums)

    for g in gen:
        for size in (0, 10, 100):
            one = g(size, seed=67)
            two = g(size, seed=67)

            assert one == two
            assert len(one) == size
            assert all(type(item) is int for item in one)


def test_empty_queue():
    with TemporaryDirectory() as dir:
        file = Path(dir) / "test_queue.json"

        with file.open(mode="w", encoding="utf8") as wfile:
            json.dump({"queue": []}, wfile)

        queue = StructQueue(file)

        assert len(queue) == 0
        assert not queue

        with pytest.raises(ErrorDellElement):
            queue.dell_item()

        with pytest.raises(IndexError):
            queue.give_item()

        assert len(queue) == 0
        assert not queue


def test_single_element() -> None:
    for sort_func in (selection, merge):
        nums = [7]

        assert sort_func(nums) == [7]
        assert nums == [7]