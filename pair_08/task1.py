try:
    a = float(input("Введіть перше число: "))
    b = float(input("Введіть друге число: "))
except ValueError:
    print("Помилка: потрібно вводити числа.")
else:
    operation = input("Введіть операцію (+, -, *, /): ")

    if operation == "+":
        print("Результат:", a + b)

    elif operation == "-":
        print("Результат:", a - b)

    elif operation == "*":
        print("Результат:", a * b)

    elif operation == "/":
        try:
            print("Результат:", a / b)
        except ZeroDivisionError:
            print("Помилка: на нуль ділити не можна.")

    else:
        print("Помилка: невідома операція.")
