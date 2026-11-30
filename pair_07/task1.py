with open("text.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

words = 0
symbols = 0

for line in lines:
    words += len(line.split())
    symbols += len(line)

print("Кількість рядків:", len(lines))
print("Кількість слів:", words)
print("Кількість символів:", symbols)

longest = ""
number = 0

for i, line in enumerate(lines, start=1):
    line = line.strip()

    if len(line) > len(longest):
        longest = line
        number = i

print("Найдовший рядок:", number)
print("Довжина:", len(longest))
print("Текст:", longest)
