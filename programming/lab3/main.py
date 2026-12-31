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


def add_matrices(mat_a: list[list[float]], mat_b: list[list[float]]) -> list[list[float]]:
    """Складывает две матрицы одинаковой размерности."""
    if len(mat_a) != len(mat_b) or any(len(r1) != len(r2) for r1, r2 in zip(mat_a, mat_b)):
        raise ValueError("Размерности матриц A и B не совпадают, сложение невозможно.")

    result: list[list[float]] = []
    for i in range(len(mat_a)):
        row = [mat_a[i][j] + mat_b[i][j] for j in range(len(mat_a[i]))]
        result.append(row)
    return result


def save_result_matrix(filename: str, matrix: list[list[float]]) -> None:
    """Записывает результирующую матрицу в выходной файл."""
    with open(filename, "w", encoding="utf-8") as file:
        for row in matrix:
            formatted = " ".join(f"{val:g}" for val in row)
            file.write(formatted + "\n")


if __name__ == "__main__":
    try:
        a = read_matrix_from_file("matrix_a.txt")
        b = read_matrix_from_file("matrix_b.txt")
        c = add_matrices(a, b)
        save_result_matrix("matrix_sum.txt", c)
        print("Сумма матриц A + B успешно записана в файл matrix_sum.txt.")
    except (FileNotFoundError, ValueError) as err:
        print(f"Выполнение прервано: {err}")
