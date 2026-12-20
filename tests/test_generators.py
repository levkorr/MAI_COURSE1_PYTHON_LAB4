import pytest

from algos.constants import GENERATORS
from algos.generators import (
    generate_duplicates,
    generate_nearly_sorted,
    generate_random,
)


@pytest.mark.parametrize("generator", GENERATORS)
@pytest.mark.parametrize("count", [0, 1, 10, 100, 1000])
def test_generators_length(generator, count):
    assert len(generator(count, 1)) == count

@pytest.mark.parametrize(
    "generator", [
        generate_random,
        generate_nearly_sorted,
        generate_duplicates,
    ])
@pytest.mark.parametrize("seed", [1, 2, 3])
def test_seed(generator, seed):
    assert generator(10, seed) == generator(10, seed)
    assert generator(10, seed) != generator(10, 5)