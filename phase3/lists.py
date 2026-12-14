# Ajifola Python - Phase 3: Lists

languages = ["Python", "JavaScript", "Java", "C++", "Go"]

print(languages)

print(languages[0])
print(languages[2])
print(languages[4])

# Reversing a list

tools = ["Docker", "Git", "Linux", "Python"]

tools.reverse()

print(tools)

# Looping through lists and calculating totals

prices = [100, 200, 300, 400]

total = 0

for price in prices:
    total += price

print("Total price:", total)


# Counting items that meet a condition

servers = [10, 25, 40, 15, 60]

count = 0

for server in servers:
    if server > 20:
        count += 1

print("Servers above 20:", count)

# List comprehensions

numbers = [2, 4, 6, 8]

doubled = [number * 2 for number in numbers]

print("Doubled numbers:", doubled)


# List comprehension with conditions

ages = [12, 18, 25, 15, 30, 16]

adults = [age for age in ages if age >= 18]

print("Adults:", adults)


# DevOps server filtering

servers = [10, 15, 25, 30, 40, 12]

active_servers = [server for server in servers if server >= 25]

print("Active servers:", active_servers)