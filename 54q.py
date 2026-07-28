import string

a = input("Enter Password: ")

s = 0

if len(a) >= 8:
    s += 1

if any(i.isupper() for i in a):
    s += 1

if any(i.islower() for i in a):
    s += 1

if any(i.isdigit() for i in a):
    s += 1

if any(i in string.punctuation for i in a):
    s += 1

print("Strength Score =", s, "/5")