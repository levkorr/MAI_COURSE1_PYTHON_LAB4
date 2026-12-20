import pytest

from algos.errors import GcdError
from algos.gcd import gcd_iterative, gcd_recursive


@pytest.mark.parametrize(
    "a, b, expected", [
        # Обычная проверка
        (48, 18, 6),
        # Простые числа
        (7, 13, 1),
        # Одинаковые числа
        (10, 10, 10),
        # Ответ не зависит от порядка
        (0, 15, 15),
        (15, 0, 15),
        # a = b = 0
        (0, 0, 0),
        # Отрицательные числа
        (-48, 18, 6),
        (-48, -18, 6),
    ])
def test_gcd(a, b, expected):
    assert gcd_iterative(a, b) == expected
    assert gcd_recursive(a, b) == expected


@pytest.mark.parametrize(
    "a, b", [
        # Строка
        (48, "18"),
        # Флоат
        (4.5, 2),
        # None
        (None, 18),
        # Список
        ([48], 18),
    ])
def test_gcd_invalid_input(a, b):
    with pytest.raises(GcdError):
        gcd_recursive(a, b)
        gcd_iterative(a, b)
