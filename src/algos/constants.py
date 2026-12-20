from .generators import (
    generate_duplicates,
    generate_nearly_sorted,
    generate_random,
    generate_reversed,
    generate_sorted,
)
from .sorting import bubble_sort, merge_sort

GCD_EEROR = "Gcd error:"
GCD_TYPE_ERROR = "Parameters of the wrong type"

STACK_ERROR = "Stack error:"
EMPTY_STACK_ERROR = "Stack is empty"

SIZES = [100, 1000, 10000]
SORTING_ALGORITHMS = [bubble_sort, merge_sort]
GENERATORS = [generate_sorted, generate_duplicates,
              generate_nearly_sorted, generate_random, generate_reversed]
REPEATS = 5
SEED = 1

ROWS_HEADLINE = ["algorithm", "generator", "size", "repeats", "time"]
