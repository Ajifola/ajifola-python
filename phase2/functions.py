
# Ajifola Python - Phase 2: Functions


# 1. Basic function
def greet():
    print("Welcome to Ajifola Python!")


greet()


# 2. Function with a parameter
def greet_user(name):
    print("Hello", name)


greet_user("Akinola")


# 3. Default parameter
def country(name="Nigeria"):
    print("I am from", name)


country()
country("Ghana")


# 4. Local and global scope
name = "Akinola"


def show_information():
    country_name = "Nigeria"
    print(name)
    print(country_name)


show_information()


# 5. Changing a global variable
def change_name():
    global name
    name = "Ajifola"


change_name()
print(name)


# 6. Return values
def calculate_age(age):
    return age + 1


next_year = calculate_age(30)
print("Next year, you will be", next_year)


# 7. Function calling another function
def calculate_discount(price):
    return price * 0.10


def calculate_final_price(price):
    discount = calculate_discount(price)
    return price - discount


print(calculate_final_price(50000))


# 8. Function with a condition
def check_age(age):
    if age >= 18:
        return "Adult"
    elif age >= 13:
        return "Teenager"
    else:
        return "Child"


print(check_age(10))
print(check_age(15))
print(check_age(25))
