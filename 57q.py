import math


def prime(a, b):
    p = []

    for i in range(a, b + 1):
        if i < 2:
            continue

        f = 1

        for j in range(2, int(math.sqrt(i)) + 1):
            if i % j == 0:
                f = 0
                break

        if f:
            p.append(i)

    return p


a = int(input("Enter Start: "))
b = int(input("Enter End: "))

x = prime(a, b)

print("Prime Numbers")
print(x)