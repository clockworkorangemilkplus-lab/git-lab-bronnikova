import string


def create_letter_star_file(filename: str, n: int) -> None:
    """Создаёт файл из N строк длины N с латинскими буквами и звёздочками."""
    if not (0 < n < 27):
        raise ValueError("Число N должно быть в диапазоне от 1 до 26.")

    alphabet = string.ascii_uppercase
    with open(filename, "w", encoding="utf-8") as file:
        for k in range(1, n + 1):
            line = alphabet[:k] + "*" * (n - k)
            file.write(line + "\n")


if __name__ == "__main__":
    out_name = input("Введите имя файла для создания (например, out.txt): ").strip()
    num_n = int(input("Введите целое число N (0 < N < 27): "))
    create_letter_star_file(out_name, num_n)
    print(f"Файл '{out_name}' успешно создан.")

def count_paragraphs(filename: str) -> int:
    """Считает количество абзацев, начинающихся с 5 пробелов."""
    paragraphs = 0
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                if line.startswith("     ") and line.strip():
                    paragraphs += 1
    except FileNotFoundError:
        print(f"Ошибка: файл '{filename}' не найден.")
        return -1
    return paragraphs

