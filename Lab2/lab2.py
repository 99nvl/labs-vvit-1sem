"""
def greet(name):
    print(f"Привет, {name}!")

greet("Даниил")


def square(number):
    return number * number
print(square(10))

def max_of_two(x, y):
    if x > y:
        return x
    else:
        return y

print (max_of_two(52, 11))


def describe_person(name, age=30):
    print(f"Имя: {name}, Возраст: {age}")

describe_person("Олег")
describe_person("Вахтан", 52)

"""
def is_prime(number):
    if number < 2:
        return False
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False
    return True

print(is_prime(12))