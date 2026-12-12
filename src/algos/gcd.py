def gcd_recursive(a, b):
    a = abs(a)
    b = abs(b)

    if b == 0:
        return a

    return gcd_recursive(b, a % b)


def gcd_iterative(a, b):
    a = abs(a)
    b = abs(b)

    while b != 0:
        temp = a
        a = b
        b = temp % b

    return a
