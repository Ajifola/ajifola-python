# Ajifola Python - Phase 3: Sets

# Creating sets

tools = {"Docker", "Git", "Linux", "Python"}

print("DevOps tools:", tools)

# Duplicate values are automatically removed

languages = {"Python", "Java", "Python", "JavaScript"}

print("Programming languages:", languages)

# Adding items to a set

tools.add("Kubernetes")
print("After adding:", tools)

# Removing items from a set

tools.remove("Git")
print("After removing Git:", tools)

# Safely removing items

tools.discard("AWS")
print("After discarding AWS:", tools)

# Counting unique items

print("Number of tools:", len(tools))

# Checking whether an item exists

print("Python available:", "Python" in tools)

print("AWS available:", "AWS" in tools)

# Set operations

set_a = {"Docker", "Git", "Linux", "Python"}
set_b = {"Python", "Java", "Linux"}

# Union: combines both sets
print("Union:", set_a.union(set_b))

# Intersection: finds common items
print("Intersection:", set_a.intersection(set_b))

# Difference: finds items in set_a but not set_b
print("Difference:", set_a.difference(set_b))