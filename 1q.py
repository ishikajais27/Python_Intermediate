# Using list comprehension

a = input("Enter words separated by space: ").split()

b = [x.upper() for x in a if len(x) >= 4]

print("Result:", b)

# Without list comprehension:

b = []

for x in a:
    if len(x) >= 4:
        b.append(x.upper())

print("Result:", b)