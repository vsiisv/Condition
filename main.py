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
    numbers = range(100000)
    count = len(numbers)
    half = count / 2
    sum = half * (half + 1)
    print(f"Сумма четных чисел от 1 до 100 равна {int(sum)}")


sum_of_even_1()
sum_of_even_2()
sum_of_even_3()
sum_of_even()
