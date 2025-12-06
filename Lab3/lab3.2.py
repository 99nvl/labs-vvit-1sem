#Задание 2

#Запись в файл через write

text = input("Введите текст для записи в файл:")
with open("user_input.txt", "w") as file:
    file.write(text + "\n")
print ("Текст успешно записан в файл.")

#Добавление в файл через append

text2 = input("Введите текст для добавления в файл:")
with open("user_input.txt", "a") as file:
    file.write(text2 + "\n")
print("Текст успешно добавлен в файл.")
