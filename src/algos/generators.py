import random


def generate_random(count, seed):
    rng = random.Random(seed)
    return [rng.randint(-1000, 1000) for _ in range(count)]


def generate_sorted(count, seed=None):
    return [i for i in range(count)]


def generate_reversed(count, seed=None):
    return [i for i in range(count-1, -1, -1)]


def generate_nearly_sorted(count, seed):
    rng = random.Random(seed)
    nums = generate_sorted(count)
    for _ in range(count//10):
        i = rng.randint(0, count-2)
        nums[i], nums[i+1] = nums[i+1], nums[i]
    return nums


def generate_duplicates(count, seed):
    rng = random.Random(seed)
    return [rng.randint(-5, 5) for _ in range(count)]
