students = []

with open("students.txt", "r", encoding="utf-8") as file:
    for line in file:
        name, score = line.strip().split(";")
        score = int(score)

        if score > 80:
            students.append([name, score])

students.sort(key=lambda x: x[1], reverse=True)

with open("result.txt", "w", encoding="utf-8") as file:
    for student in students:
        print(student[0] + ";" + str(student[1]), file=file)

print("Результати записано у файл result.txt")
