s = input("Enter sentence: ")

a = s.split()

b = []

for x in a:
    b.append(x[::-1])

print(" ".join(b))