#Задание 1

#Создаем файл и записываем пару строк
with open ("example.txt", "w") as file:
    file.write("Привет, если что тут написана важная информация\n")
    file.write("Тут должно быть что-то написано есть что\n")
    file.write("Здесь не так пусто как кажется\n")

#Читаем весь файл
with open("example.txt", "r") as file:
    content = file.read()
    print(content)

#Читаем построчно
with open ("example.txt", "r") as file:
    for line in file:
        print(line.strip())

#Выбор типа чтения
def read_file(mode):
    with open("example.txt", "r") as file:
        if mode == "all":
            content = file.read()
            print("Содержимое файла целиком:")
            print(content)
        elif mode == "lines":
            print("Содержимое файла построчно:")
            for line in file:
                print(line.strip())
        else:
            print("Неизвестный режим чтения.")

mode = input("Как читать файл? (all/lines): ")
read_file(mode)

