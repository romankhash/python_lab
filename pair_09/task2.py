def input_grade():
    while True:
        try:
            grade = int(input("Введіть оцінку від 1 до 12: "))

            if grade < 1 or grade > 12:
                raise ValueError("Оцінка повинна бути від 1 до 12.")

            return grade

        except ValueError as error:
            if str(error) == "invalid literal for int()":
                print("Помилка: потрібно ввести ціле число.")
            else:
                print("Помилка:", error)


grade = input_grade()
print("Прийнято:", grade)
