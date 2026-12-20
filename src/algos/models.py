from .constants import EMPTY_STACK_ERROR
from .errors import StackError


class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if not self._items:
            raise StackError(EMPTY_STACK_ERROR)
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise StackError(EMPTY_STACK_ERROR)
        return self._items[-1]

    def __len__(self):
        return len(self._items)

    def __bool__(self):
        return False if len(self._items) == 0 else True
