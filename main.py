import random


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
            height = int(input("Количество строк: "))
            width = int(input("Количество столбцов: "))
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
                        value = int(input(f"Элемент [{row}, {column}]: "))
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
                for row in array:
                    print(row)

        elif choice == "4":
            if not array:
                print("Сначала создай массив.")
                continue

            print("\nФункции:")
            print("1. Напечатать индексы отрицательных элементов")
            print("2. Показать элементы, кратные 5, и их индексы")
            print("3. Вычислить суммы строк и столбцов")
            print("4. Найти сумму чётных элементов")
            print("5. Вычесть последнюю строку из остальных")
            print("0. Назад")
            function_choice = input("Выбери функцию: ")

            if function_choice == "1":
                found = False
                for row in range(height):
                    for column in range(width):
                        if array[row][column] < 0:
                            print(
                                f"Отрицательный элемент {array[row][column]}: "
                                f"индекс [{row}, {column}]"
                            )
                            found = True
                if not found:
                    print("Отрицательных элементов нет.")

            elif function_choice == "2":
                found = False
                for row in range(height):
                    for column in range(width):
                        if array[row][column] % 5 == 0:
                            print(
                                f"Элемент {array[row][column]} кратен 5: "
                                f"индекс [{row}, {column}]"
                            )
                            found = True
                if not found:
                    print("Элементов, кратных 5, нет.")

            elif function_choice == "3":
                for row in range(height):
                    print(f"Сумма строки {row}: {sum(array[row])}")
                for column in range(width):
                    column_sum = sum(
                        array[row][column] for row in range(height)
                    )
                    print(f"Сумма столбца {column}: {column_sum}")

            elif function_choice == "4":
                even_sum = 0
                for row in range(height):
                    for column in range(width):
                        if array[row][column] % 2 == 0:
                            even_sum += array[row][column]
                print(f"Сумма чётных элементов: {even_sum}")

            elif function_choice == "5":
                if height < 2:
                    print("Для преобразования нужно не меньше двух строк.")
                else:
                    last_row = array[-1]
                    for row in range(height - 1):
                        for column in range(width):
                            array[row][column] -= last_row[column]

                    print("Преобразованный массив:")
                    for row in array:
                        print(row)

            elif function_choice != "0":
                print("Такой функции пока нет.")

        elif choice == "0":
            print("Программа завершена.")
            break
        else:
            print("Такого пункта меню нет.")


if __name__ == "__main__":
    main()