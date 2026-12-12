class AlgosError(Exception):
    "Родительский класс всех ошибок пакета"

class GcdError(AlgosError):
    "Ошибка НОД"
    def __init__(self, error):
        super().__init__(f"gcd error: {error}")