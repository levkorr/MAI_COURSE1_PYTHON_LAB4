import pytest

from algos.errors import StackError
from algos.models import Stack


def test_empty_stack():
    stack = Stack()

    assert len(stack) == 0
    assert bool(stack) is False


@pytest.mark.parametrize("items", [
    [1],
    [1, 2, 3],
    [-5, 0, 5],
    [2, 2, 2],
    ["a", "b", "c"],
])
def test_push(items):
    stack = Stack()

    for item in items:
        stack.push(item)

    assert len(stack) == len(items)
    assert bool(stack) is True
    assert stack.peek() == items[-1]


@pytest.mark.parametrize("items", [
    [1],
    [1, 2, 3],
    [-5, 0, 5],
    [2, 2, 2],
    ["a", "b", "c"],
])
def test_pop_peek(items):
    stack = Stack()

    for item in items:
        stack.push(item)

    for item in reversed(items):
        assert stack.peek() == item
        assert stack.pop() == item

    assert len(stack) == 0
    assert bool(stack) is False

@pytest.mark.parametrize("method", ["pop", "peek"])
def test_empty_stack_error(method):
    stack = Stack()

    with pytest.raises(StackError):
        getattr(stack, method)()