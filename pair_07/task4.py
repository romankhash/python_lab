students = {}

with open("grades.csv", "r", encoding="utf-8") as file:
    for line in file:
        name, subject, grade = line.strip().split(";")
        grade = int(grade)

        if name not in students:
            students[name] = []

        students[name].append(grade)


def average(numbers):
    return sum(numbers) / len(numbers)


results = []

for name in students:
    avg = average(students[name])
    count = len(students[name])
    results.append([name, count, avg])

results.sort(key=lambda x: x[2], reverse=True)

best = results[0][2]

with open("report.txt", "w", encoding="utf-8") as file:
    for student in results:
        print(student[0], "- оцінок:", student[1],
              "- середній:", round(student[2], 2), file=file)

    print("Найкращий результат:", file=file)

    for student in results:
        if student[2] == best:
            print(student[0], "-", round(best, 2), file=file)

print("Звіт створено!")
