from .constants import WRONG_TYPE_SORT
from .errors import SortError


def sort_validation(nums: object) -> None:
    """ Проверяет тип списка и его элементов

    Args:
        nums: Список целых чисел

    Returns:
        None

    Raises:
        SortError: Если аргумент не является списком или содержит
            элементы недопустимого типа
    """
    if not isinstance(nums, list):
        raise SortError(WRONG_TYPE_SORT)
    if not all(isinstance(num, int) for num in nums):
        raise SortError(WRONG_TYPE_SORT)


def bubble_sort(nums: list[int]) -> list[int]:
    """ Сортирует список методом пузырька по возрастанию

    Args:
        nums: Список целых чисел

    Returns:
        nums: Новый отсортированный список

    Raises:
        SortError: Если переданы данные недопустимого типа
    """
    sort_validation(nums)

    nums = nums.copy()
    swapped = True
    n = len(nums)-1
    while swapped:
        swapped = False
        for i in range(n):
            if nums[i] > nums[i+1]:
                nums[i], nums[i+1] = nums[i+1], nums[i]
                swapped = True
        n -= 1
    return nums


def merge(left: list[int], right: list[int]) -> list[int]:
    """ Объединяет два отсортированных списка в один

    Args:
        left: Первый отсортированный список
        right: Второй отсортированный список

    Returns:
        result: Новый отсортированный список
    """
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def merge_sort(nums: list[int]) -> list[int]:
    """ Сортирует список методом слияния по возрастанию

    Args:
        nums: Список целых чисел

    Returns:
        list: Новый отсортированный список

    Raises:
        SortError: Если переданы данные недопустимого типа
    """
    sort_validation(nums)

    if len(nums) <= 1:
        return nums.copy()

    mid = len(nums)//2

    left = nums[:mid]
    right = nums[mid:]

    left = merge_sort(left)
    right = merge_sort(right)

    return merge(left, right)
