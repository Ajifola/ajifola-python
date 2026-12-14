
# Ajifola Python - Phase 2: Loops


# 1. For loop: Count from 1 to 10
def count_numbers():
    for number in range(1, 11):
        print(number)


count_numbers()


# 2. For loop with a parameter
def count_to_limit(limit):
    for number in range(1, limit + 1):
        print(number)


count_to_limit(5)


# 3. Display odd numbers
def odd_numbers(limit):
    for number in range(1, limit + 1):
        if number % 2 != 0:
            print(number)


odd_numbers(10)


# 4. Display even numbers
def even_numbers(limit):
    for number in range(1, limit + 1):
        if number % 2 == 0:
            print(number)


even_numbers(10)


# 5. Using if/else inside a loop
def check_numbers(limit):
    for number in range(1, limit + 1):
        if number % 2 == 0:
            print(number, "is even")
        else:
            print(number, "is odd")


check_numbers(5)


# 6. While loop: Countdown
def countdown():
    number = 10

    while number >= 1:
        print(number)
        number -= 1

    print("Blast off!")


countdown()


# 7. Break example
for number in range(1, 6):
    if number == 3:
        break
    print(number)


# 8. Continue example
for number in range(1, 6):
    if number == 3:
        continue
    print(number)
