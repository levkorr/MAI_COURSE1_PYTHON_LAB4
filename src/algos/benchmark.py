import csv
import time
from collections.abc import Callable
from statistics import median

from .constants import (
    GENERATORS,
    REPEATS,
    ROWS_HEADLINE,
    SEED,
    SIZES,
)
from .sorting import bubble_sort, merge_sort

SortingFunction = Callable[[list[int]], list[int]]
SORTING_ALGORITHMS: list[SortingFunction] = [bubble_sort, merge_sort]


def measure_time(fn: SortingFunction, nums: list[int]) -> float:
    """ Измеряет время выполнения функции

    Args:
        fn: Функция сортировки
        nums: Входной список

    Returns:
        float: Время выполнения функции в секундах
    """
    start = time.perf_counter()
    fn(nums)
    end = time.perf_counter()
    return end-start


def benchmark(fn: SortingFunction, nums: list[int], repeats: int = 5) -> float:
    """ Выполняет несколько замеров времени работы алгоритма

    Args:
        fn: Функция сортировки
        nums: Исходный список
        repeats: Количество повторов

    Returns:
        float: Медианное время выполнения в секундах
    """
    runs = [measure_time(fn, nums.copy()) for _ in range(repeats)]
    return median(runs)


def run_benchmark() -> None:
    """ Сравнивает время выполнения сортировок на различных наборах данных
        записывает результаты в CSV-файл
    Args:
        None

    Returns:
        None
    """
    with open("benchmark.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(ROWS_HEADLINE)
        for count in SIZES:
            for generator in GENERATORS:
                nums = generator(count, SEED)

                for fn in SORTING_ALGORITHMS:
                    result = benchmark(fn, nums, REPEATS)

                    row_data = [fn.__name__, generator.__name__,
                                count, REPEATS, f"{result:.9f}"]
                    writer.writerow(row_data)
