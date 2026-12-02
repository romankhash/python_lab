students = []
skipped = 0

try:
    with open("students.txt", "r", encoding="utf-8") as file:
        for number, line in enumerate(file, start=1):
            parts = line.strip().split(";")

            if len(parts) != 2 or parts[0].strip() == "":
                print("Рядок", number, "пропущено: неправильний формат.")
                skipped += 1
                continue

            name = parts[0].strip()

            try:
                score = int(parts[1].strip())
            except ValueError:
                print("Рядок", number, "пропущено: бал не є числом.")
                skipped += 1
                continue

            if score < 0 or score > 100:
                print("Рядок", number, "пропущено: бал поза діапазоном.")
                skipped += 1
                continue

            students.append([name, score])

except FileNotFoundError:
    print("Помилка: файл students.txt не знайдено.")

else:
    students.sort(key=lambda x: x[1], reverse=True)

    with open("report.txt", "w", encoding="utf-8") as file:
        for student in students:
            print(student[0], ";", student[1], file=file)

    print("Правильних записів:", len(students))
    print("Пропущено:", skipped)
    print("Створено report.txt")
