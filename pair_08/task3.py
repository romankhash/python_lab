students = ["Іван", "Олег", "Андрій", "Максим"]

subjects = {
    "Математика": 10,
    "Українська мова": 11,
    "Історія": 9,
    "Інформатика": 12
}

print("1 - Знайти учня за індексом")
print("2 - Знайти оцінку за предметом")

choice = input("Ваш вибір: ")

if choice == "1":
    try:
        index = int(input("Введіть індекс учня: "))

        try:
            print("Учень:", students[index])
        except IndexError:
            print("Помилка: учня з таким індексом немає.")

    except ValueError:
        print("Помилка: індекс повинен бути числом.")

elif choice == "2":
    subject = input("Введіть назву предмета: ")

    try:
        print("Оцінка:", subjects[subject])
    except KeyError:
        print("Помилка: такого предмета немає.")

else:
    print("Помилка: невідомий пункт меню.")
