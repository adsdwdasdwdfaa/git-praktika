"""Операции с целочисленной матрицей. Вариант 8."""
import random


def find_elements(array, condition):
    """Вернуть координаты и значения подходящих элементов."""
    return [(i, j, value) for i, row in enumerate(array)
            for j, value in enumerate(row) if condition(value)]


def row_column_sums(array):
    """Посчитать суммы строк и столбцов прямоугольной матрицы."""
    return [sum(row) for row in array], [sum(col) for col in zip(*array)]


def even_sum(array):
    return sum(value for row in array for value in row if value % 2 == 0)


def subtract_last_row(array):
    """Изменить все строки, кроме последней, на месте."""
    last = array[-1]
    for row in array[:-1]:
        for j, value in enumerate(last):
            row[j] -= value


def show_array(array):
    for row in array:
        print(row)


def run_function(array):
    print("\nФункции:")
    print("1. Напечатать индексы отрицательных элементов")
    print("2. Показать элементы, кратные 5, и их индексы")
    print("3. Вычислить суммы строк и столбцов")
    print("4. Найти сумму чётных элементов")
    print("5. Вычесть последнюю строку из остальных")
    print("0. Назад")
    action = input("Выбери функцию: ").strip()

    if action in ("1", "2"):
        if action == "1":
            matches = find_elements(array, lambda x: x < 0)
            label = "Отрицательный элемент {}"
            empty = "Отрицательных элементов нет."
        else:
            matches = find_elements(array, lambda x: x % 5 == 0)
            label = "Элемент {} кратен 5"
            empty = "Элементов, кратных 5, нет."
        if not matches:
            print(empty)
        for i, j, value in matches:
            print(f"{label.format(value)}: индекс [{i}, {j}]")
    elif action == "3":
        rows, columns = row_column_sums(array)
        for i, total in enumerate(rows):
            print(f"Сумма строки {i}: {total}")
        for j, total in enumerate(columns):
            print(f"Сумма столбца {j}: {total}")
    elif action == "4":
        print(f"Сумма чётных элементов: {even_sum(array)}")
    elif action == "5":
        if len(array) < 2:
            print("Для преобразования нужно не меньше двух строк.")
        else:
            subtract_last_row(array)
            print("Преобразованный массив:")
            show_array(array)
    elif action != "0":
        print("Такой функции пока нет.")


def read_int(prompt, positive=False):
    """Повторять ввод до получения допустимого целого числа."""
    while True:
        try:
            number = int(input(prompt))
        except ValueError:
            print("Введи целое число.")
            continue
        if not positive or number > 0:
            return number
        print("Размер должен быть больше нуля.")


def main():
    array = []
    height = 0
    width = 0

    while True:
        print("\n=== Работа с двумерным массивом ===")
        print("1. Ввести размер массива")
        print("2. Создать массив")
        print("3. Показать массив")
        print("4. Выполнить функции")
        print("0. Выход")

        choice = input("Выбери пункт: ")

        if choice == "1":
            height = read_int("Количество строк: ", positive=True)
            width = read_int("Количество столбцов: ", positive=True)
            array = []
            print(f"Размер массива: {height} строк × {width} столбцов.")

        elif choice == "2":
            if height <= 0 or width <= 0:
                print("Сначала введи размер массива.")
                continue

            print("1. Заполнить вручную")
            print("2. Заполнить случайными числами от 0 до 100")
            create_choice = input("Выбери способ: ")

            if create_choice == "1":
                array = []
                for row in range(height):
                    current_row = []
                    for column in range(width):
                        value = read_int(f"Элемент [{row}, {column}]: ")
                        current_row.append(value)
                    array.append(current_row)
                print("Массив заполнен.")

            elif create_choice == "2":
                array = [
                    [random.randint(0, 100) for _ in range(width)]
                    for _ in range(height)
                ]
                print("Массив заполнен случайными числами.")
            else:
                print("Такого способа заполнения нет.")

        elif choice == "3":
            if not array:
                print("Массив ещё не создан.")
            else:
                show_array(array)

        elif choice == "4":
            if not array:
                print("Сначала создай массив.")
                continue

            run_function(array)

        elif choice == "0":
            print("Программа завершена.")
            break
        else:
            print("Такого пункта меню нет.")


if __name__ == "__main__":
    main()
