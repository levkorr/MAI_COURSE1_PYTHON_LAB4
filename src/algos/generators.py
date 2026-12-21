import random


def generate_random(count: int, seed: int) -> list[int]:
    """ Генерирует список случайных целых чисел

    Args:
        count: Количество элементов
        seed: Начальное состояние генератора случайных чисел

    Returns:
        list: Список случайных чисел от -1000 до 1000
    """
    rng = random.Random(seed)
    return [rng.randint(-1000, 1000) for _ in range(count)]


def generate_sorted(count: int, seed: int | None = None) -> list[int]:
    """ Генерирует список чисел в порядке возрастания

    Args:
        count: Количество элементов
        seed: Не используется

    Returns:
        list: Отсортированный список
    """
    return [i for i in range(count)]


def generate_reversed(count: int, seed: int | None = None) -> list[int]:
    """ Генерирует список чисел в порядке убывания

    Args:
        count: Количество элементов
        seed: Не используется

    Returns:
        list: Обратно отсортированный список
    """
    return [i for i in range(count-1, -1, -1)]


def generate_nearly_sorted(count: int, seed: int) -> list[int]:
    """ Генерирует почти отсортированный список перестановками соседних элементов

    Args:
        count: Количество элементов
        seed: Начальное состояние генератора случайных чисел

    Returns:
        nums: Почти отсортированный список
    """
    rng = random.Random(seed)
    nums = generate_sorted(count)
    for _ in range(count//10):
        i = rng.randint(0, count-2)
        nums[i], nums[i+1] = nums[i+1], nums[i]
    return nums


def generate_duplicates(count: int, seed: int) -> list[int]:
    """ Генерирует список с большим количеством повторяющихся элементов

    Args:
        count: Количество элементов
        seed: Начальное состояние генератора случайных чисел

    Returns:
        list: Список случайных чисел от -5 до 5
    """
    rng = random.Random(seed)
    return [rng.randint(-5, 5) for _ in range(count)]
