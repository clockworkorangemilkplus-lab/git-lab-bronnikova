def write_matrix_to_file(filename: str, matrix: list[list[float]]) -> None:
    """Записывает матрицу в текстовый файл построчно через пробел."""
    with open(filename, "w", encoding="utf-8") as file:
        for row in matrix:
            line = " ".join(str(elem) for elem in row)
            file.write(line + "\n")


if __name__ == "__main__":
    matrix_a = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
    ]
    matrix_b = [
        [9, 8, 7],
        [6, 5, 4],
        [3, 2, 1],
    ]

    write_matrix_to_file("matrix_a.txt", matrix_a)
    write_matrix_to_file("matrix_b.txt", matrix_b)
    print("Файлы matrix_a.txt и matrix_b.txt успешно созданы.")

def read_matrix_from_file(filename: str) -> list[list[float]]:
    """Считывает матрицу неизвестной размерности из файла с проверкой ошибок."""
    matrix: list[list[float]] = []
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                stripped = line.strip()
                if stripped:
                    row = [float(item) for item in stripped.split()]
                    matrix.append(row)
    except FileNotFoundError:
        print(f"Ошибка: файл '{filename}' не найден.")
        raise
    except ValueError:
        print(f"Ошибка: файл '{filename}' содержит некорректные данные.")
        raise
    return matrix
