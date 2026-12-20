import csv
import time
from statistics import median

from .constants import (
    GENERATORS,
    REPEATS,
    ROWS_HEADLINE,
    SEED,
    SIZES,
)
from .sorting import bubble_sort, merge_sort

SORTING_ALGORITHMS = [bubble_sort, merge_sort]

def measure_time(fn, nums):
    start = time.perf_counter()
    fn(nums)
    end = time.perf_counter()
    return end-start


def benchmark(fn, nums, repeats=5):
    runs = [measure_time(fn, nums.copy()) for _ in range(repeats)]
    return median(runs)


def run_benchmark():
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
