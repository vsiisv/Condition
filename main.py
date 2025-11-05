# Сумма всех четных чисел от 1 до 100
def sum_of_even_1():
    sum = 0
    for number in range(0, 101, 2):
        sum += number
    print(f"Сумма четных чисел от 1 до 100 равна {sum}")


def sum_of_even_2():
    sum = 0
    for number in range(1, 101):
        if number % 2 == 0:
            sum += number
    print(f"Сумма четных чисел от 1 до 100 равна {sum}")


def sum_of_even_3():
    sum = 0
    count = 0
    while count <= 100:
        if count % 2 == 0:
            sum += count
        count += 1
    print(f"Сумма четных чисел от 1 до 100 равна {sum}")


def sum_of_even():
    numbers = range(100)
    count = len(numbers)
    half = count / 2
    sum = half * (half + 1)
    print(f"Сумма четных чисел от 1 до 100 равна {int(sum)}")


# Список квадратов всех нечетных чисел
def squares():
    squares_of_odd = [num**2 for num in range(1, 10) if num % 2 != 0]
    print(f"Список квадратов нечетных чисел от 1 до 10: {squares_of_odd}")


sum_of_even_1()
sum_of_even_2()
sum_of_even_3()
sum_of_even()
squares()
