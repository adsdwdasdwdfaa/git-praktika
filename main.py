def main():
    while True:
        print("\n=== Работа с двумерным массивом ===")
        print("1. Ввести размер массива")
        print("2. Создать массив")
        print("3. Показать массив")
        print("4. Выполнить функции")
        print("0. Выход")

        choice = input("Выбери пункт: ")

        if choice == "0":
            print("Программа завершена.")
            break
        else:
            print("Этот пункт добавим позже.")


if __name__ == "__main__":
    main()