#Задание 1
import math
from datetime import datetime

#Вычисление корня
number = int(input("Введите число, короень которого хотите узнать: "))
result = math.sqrt(number)
rounded_result = round(result, 1)
print("Квадратный корень из", number, "равен", result)
print("Округленный корень из", number, "равен", rounded_result)

#Текущая дата и время
now = datetime.now()
print("Дата и время")
print(now.strftime("%d.%m.%Y, %H:%M"))


print("Сегодня: ", now.date())
print("Сейчас: ", now.strftime("%H:%M:%S"))