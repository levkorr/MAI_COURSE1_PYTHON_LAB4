from .constants import EMPTY_STACK_ERROR
from .errors import StackError


class Stack:
    """ Стек, работающий по принципу LIFO """
    def __init__(self):
        self._items = []

    def push(self, item):
        """ Добавляет элемент на вершину стека

        Args:
            item: Добавляемый элемент

        Returns:
            None
        """
        self._items.append(item)

    def pop(self):
        """ Удаляет и возвращает верхний элемент стека

        Returns:
            Удалённый элемент

        Raises:
            StackError: Если стек пуст
        """
        if not self._items:
            raise StackError(EMPTY_STACK_ERROR)
        return self._items.pop()

    def peek(self):
        """ Возвращает верхний элемент стека

        Returns:
            Верхний элемент стека

        Raises:
            StackError: Если стек пуст
        """
        if not self._items:
            raise StackError(EMPTY_STACK_ERROR)
        return self._items[-1]

    def __len__(self):
        """ Возвращает количество элементов в стеке """
        return len(self._items)

    def __bool__(self):
        """ Возвращает True, если стек не пуст, иначе False """
        return len(self._items) != 0
