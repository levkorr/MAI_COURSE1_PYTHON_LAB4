from .constants import GCD_EEROR, STACK_ERROR


class AlgosError(Exception):
    "Родительский класс всех ошибок пакета"


class GcdError(AlgosError):
    "Ошибка НОД"

    def __init__(self, error):
        super().__init__(GCD_EEROR + error)


class StackError(AlgosError):
    "Ошибка Стэка"

    def __init__(self, error):
        super().__init__(STACK_ERROR + error)
