#Задание 3

filename = input("Введите имя файла для чтения: ")

try:
    with open(filename, "r") as file:
        print(file.read())
except FileNotFoundError:
    print(f"Ошибка: файл '{filename}' не найден!")