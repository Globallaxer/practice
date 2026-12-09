def get_matrix_size():
    """Запрос и валидация размера матрицы."""
    while True:
        try:
            n = int(input("Введите размерность квадратной матрицы (n): "))
            if n <= 0:
                print("Ошибка: размерность должна быть положительным числом. Попробуйте снова.")
                continue
            return n
        except ValueError:
            print("Ошибка: введено не целое число. Попробуйте снова.")


def get_matrix(n):
    """Ввод элементов матрицы построчно."""
    matrix = []
    print(f"Введите элементы матрицы {n}x{n} (вещественные числа через пробел):")
    for i in range(n):
        while True:
            row_input = input(f"Строка {i + 1}: ")
            try:
                row = [float(x) for x in row_input.split()]
                if len(row) != n:
                    print(f"Ошибка: в строке должно быть ровно {n} элементов. Попробуйте снова.")
                    continue
                matrix.append(row)
                break
            except ValueError:
                print("Ошибка: введены некорректные данные. Используйте числа через пробел.")
    return matrix


def transpose_matrix(matrix):
    """Транспонирование квадратной матрицы."""
    n = len(matrix)
    transposed = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            transposed[i][j] = matrix[j][i]
    return transposed


def print_matrix(matrix, title):
    """Красивый вывод матрицы в консоль."""
    print(f"\n{title}")
    for row in matrix:
        formatted_row = [f"{x:.1f}".rstrip('0').rstrip('.') if x == int(x) else f"{x:.4f}" for x in row]
        print("  ".join(formatted_row))


def main():
    print("--- Программа транспонирования квадратной матрицы ---")
    n = get_matrix_size()
    matrix = get_matrix(n)
    print_matrix(matrix, "Исходная матрица:")
    transposed = transpose_matrix(matrix)
    print_matrix(transposed, "Транспонированная матрица:")
    input("\nНажмите Enter для выхода...")


if __name__ == "__main__":
    main()
