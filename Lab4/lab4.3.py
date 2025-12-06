from pocket import factorial, is_even, multiply
num1 = int(input("Введите первое число:"))
num2 = int(input("Введите второе число:"))

print("Проверка на четность первого и второго числа: ", is_even.is_even(num1, num2))
print("Результат перемножения двух чисел: ", multiply.multiply(num1, num2))
print("Факториал первого числа равен:", factorial.factorial(num1))
