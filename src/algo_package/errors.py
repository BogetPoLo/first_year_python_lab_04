class BaseError(Exception):
    """Основной класс для всех ошибок"""
    pass


class ErrorDellElement(BaseError):
    """Попытка удалить элемент, которого нет"""
    pass


class RequiredArgumentIsMissing(BaseError):
    """Отсутствует --action у queue-structures"""
    pass


class GCDRecursionError(BaseError):
    """Превышена глубина рекурсии при вычислении НОД"""
    pass