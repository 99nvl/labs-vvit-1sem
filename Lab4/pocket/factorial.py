def factorial(num1):
    if num1 < 0:
        return "Ошибка"
    result = 1
    for i in range(1, num1 + 1):
        result *= i
    return result