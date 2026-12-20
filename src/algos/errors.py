from .constants import STACK_ERROR

class AlgosError(Exception):
    "Родительский класс всех ошибок пакета"

class GcdError(AlgosError):
    "Ошибка НОД"
    def __init__(self, error):
        super().__init__(f"gcd error: {error}")

class StackError(AlgosError):
    "Ошибка Стэка"
    def __init(self,error):
        super().__init__(STACK_ERROR + error)