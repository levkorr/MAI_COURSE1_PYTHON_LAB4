from .constants import GCD_TYPE_ERROR
from .errors import GcdError


def gcd_validation(a: object, b: object) -> None:
    """ Проверяет типы аргументов для нахождения НОД

    Args:
        a: Первое целое число
        b: Второе целое число

    Returns:
        None

    Raises:
        GcdError: Если один из аргументов не является целым числом
    """
    if not isinstance(a, int) or not isinstance(b, int):
        raise GcdError(GCD_TYPE_ERROR)


def gcd_recursive(a: int, b: int) -> int:
    """ Находит НОД двух чисел рекурсивным алгоритмом Евклида

    Args:
        a: Первое целое число
        b: Второе целое число

    Returns:
        int: Наибольший общий делитель двух чисел

    Raises:
        GcdError: Если один из аргументов не является целым числом
        RecursionError: Если превышена допустимая глубина рекурсии
    """
    gcd_validation(a, b)
    a = abs(a)
    b = abs(b)

    if b == 0:
        return a

    return gcd_recursive(b, a % b)


def gcd_iterative(a: int, b: int) -> int:
    """ Находит НОД двух чисел итеративным алгоритмом Евклида

    Args:
        a: Первое целое число
        b: Второе целое число

    Returns:
        int: Наибольший общий делитель двух чисел

    Raises:
        GcdError: Если один из аргументов не является целым числом
    """
    gcd_validation(a, b)
    a = abs(a)
    b = abs(b)

    while b != 0:
        temp = a
        a = b
        b = temp % b

    return a
