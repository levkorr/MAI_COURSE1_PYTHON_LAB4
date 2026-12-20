import pytest

from algos.benchmark import SORTING_ALGORITHMS
from algos.constants import SIZES
from algos.errors import SortError
from algos.generators import generate_random


@pytest.mark.parametrize("fn", SORTING_ALGORITHMS)
@pytest.mark.parametrize("nums", [
    [],
    [1],
    [1, 2, 3, 4, 5],
    [5, 4, 3, 2, 1],
    [3, 1, 3, 2, 1],
    [-5, -1, -3, 0, 2],
    [2, 2, 2, 2],
])
def test_sorting(fn, nums):
    original = nums.copy()
    assert fn(nums) == sorted(nums)
    assert original == nums


@pytest.mark.parametrize("fn", SORTING_ALGORITHMS)
@pytest.mark.parametrize("count", SIZES)
@pytest.mark.parametrize("seed", [1, 2, 3])
def test_sorting_random(fn, count, seed):
    nums = generate_random(count, seed)

    assert fn(nums) == sorted(nums)

@pytest.mark.parametrize("fn", SORTING_ALGORITHMS)
@pytest.mark.parametrize("nums", [
    # Неверный тип аргумента
    123,
    "123",
    None,
    (1, 2, 3),

    # Неверный тип элементов списка
    [1, "2", 3],
    [1, 2.5, 3],
    [1, None, 3],
    [[1], [2], [3]],
])
def test_sorting_invalid_input(fn, nums):
    with pytest.raises(SortError):
        fn(nums)