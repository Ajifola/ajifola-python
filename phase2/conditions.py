
# Ajifola Python - Phase 2: Conditional Logic


# 1. Basic if, elif and else
def check_age(age):
    if age >= 18:
        print("You are an adult.")
    elif age >= 13:
        print("You are a teenager.")
    elif age >= 5:
        print("You are a child.")
    else:
        print("You are a baby.")


check_age(30)
check_age(15)
check_age(10)
check_age(3)


# 2. Combining a function, condition and loop
def check_numbers(limit):
    for number in range(1, limit + 1):
        if number % 2 == 0:
            print(number, "is even")
        else:
            print(number, "is odd")


check_numbers(10)
