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


def count_characters(text: str) -> dict[str, int]:
    """Подсчитывает количество вхождений каждого символа в строку."""
    char_counts: dict[str, int] = {}
    for char in text:
        if char in char_counts:
            char_counts[char] += 1
        else:
            char_counts[char] = 1
    return char_counts


if __name__ == "__main__":
    print("1. Путь (t=5, v0=2, a=3):", calculate_distance(5, v0=2.0, a=3.0))
    print("   Путь (только t=5, покой):", calculate_distance(5))

    sample = "Привет мир Python"
    print("2. Текст без изменений:", transform_text(sample))
    print("   Верхний регистр + без пробелов:", transform_text(sample, to_upper=True, remove_spaces=True))

    print("3. Частота символов в 'abracadabra':", count_characters("abracadabra"))
