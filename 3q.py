s = input("Enter string: ")

s = s.lower().replace(" ", "")

c = {}

for x in s:
    c[x] = c.get(x, 0) + 1

print(c)