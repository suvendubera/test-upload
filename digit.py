number = 7536
print(number)

while number > 0:

    Digit = number % 10
    number = number // 10

    print(Digit, end=" ")