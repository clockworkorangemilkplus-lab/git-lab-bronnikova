def calculate_distance(time: float, v0: float = 0.0, a: float = 0.0) -> float:
    """Вычисляет пройденный путь при равноускоренном движении.

    Args:
        time: Время движения (с).
        v0: Начальная скорость (м/с), по умолчанию 0.0.
        a: Постоянное ускорение (м/с^2), по умолчанию 0.0.

    Returns:
        Пройденный телом путь (м).
    """
    return v0 * time + (a * (time ** 2)) / 2


def transform_text(text: str, **kwargs) -> str:
    """Применяет текстовые преобразования на основе переданных kwargs.

    Поддерживаемые ключи:
        to_upper (bool): перевести текст в верхний регистр (по умолчанию False).
        remove_spaces (bool): удалить пробелы из текста (по умолчанию False).
    """
    result = text
    if kwargs.get("to_upper", False):
        result = result.upper()
    if kwargs.get("remove_spaces", False):
        result = result.replace(" ", "")
    return result
