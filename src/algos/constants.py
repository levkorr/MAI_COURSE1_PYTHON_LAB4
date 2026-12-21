from collections.abc import Callable

from .generators import (
    generate_duplicates,
    generate_nearly_sorted,
    generate_random,
    generate_reversed,
    generate_sorted,
)

GCD_EEROR = "Gcd error:"
GCD_TYPE_ERROR = "Parameters of the wrong type"

STACK_ERROR = "Stack error:"
EMPTY_STACK_ERROR = "Stack is empty"

SORT_ERROR = "Sort error:"
WRONG_TYPE_SORT = "Wrong item type"

SIZES = [100, 1000, 10000]
GENERATORS: list[Callable[[int, int], list[int]]] = [
    generate_sorted,
    generate_duplicates,
    generate_nearly_sorted,
    generate_random,
    generate_reversed,
]
REPEATS = 5
SEED = 1

ROWS_HEADLINE = ["algorithm", "generator", "size", "repeats", "time"]
