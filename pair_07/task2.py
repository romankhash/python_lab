word = input("Введіть текст для пошуку: ")
found = False

with open("text.txt", "r", encoding="utf-8") as file:
    for i, line in enumerate(file, start=1):
        if word.lower() in line.lower():
            print(i, line.strip())
            found = True

if found == False:
    print("Такого тексту не знайдено")
