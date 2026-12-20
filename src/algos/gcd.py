from .constants import GCD_TYPE_ERROR
from .errors import GcdError


def gcd_validation(a, b):
    if not isinstance(a, int) or not isinstance(b, int):
        raise GcdError(GCD_TYPE_ERROR)


def gcd_recursive(a, b):
    gcd_validation(a, b)
    a = abs(a)
    b = abs(b)

    if b == 0:
        return a

    return gcd_recursive(b, a % b)


def gcd_iterative(a, b):
    gcd_validation(a, b)
    a = abs(a)
    b = abs(b)

    while b != 0:
        temp = a
        a = b
        b = temp % b

    return a
