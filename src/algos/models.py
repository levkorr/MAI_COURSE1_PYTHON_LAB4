from typing import Generic, TypeVar

from .constants import EMPTY_STACK_ERROR
from .errors import StackError

T = TypeVar("T")


class Stack(Generic[T]):
    """ Стек, работающий по принципу LIFO """
    def __init__(self) -> None:
        self._items: list[T] = []

    def push(self, item: T) -> None:
        """ Добавляет элемент на вершину стека

        Args:
            item: Добавляемый элемент

        Returns:
            None
        """
        self._items.append(item)

    def pop(self) -> T:
        """ Удаляет и возвращает верхний элемент стека

        Returns:
            Удалённый элемент

        Raises:
            StackError: Если стек пуст
        """
        if not self._items:
            raise StackError(EMPTY_STACK_ERROR)
        return self._items.pop()

    def peek(self) -> T:
        """ Возвращает верхний элемент стека

        Returns:
            Верхний элемент стека

        Raises:
            StackError: Если стек пуст
        """
        if not self._items:
            raise StackError(EMPTY_STACK_ERROR)
        return self._items[-1]

    def __len__(self) -> int:
        """ Возвращает количество элементов в стеке """
        return len(self._items)

    def __bool__(self) -> bool:
        """ Возвращает True, если стек не пуст, иначе False """
        return len(self._items) != 0
