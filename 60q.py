import random
import string

a = int(input("Enter Password Length: "))

u = string.ascii_uppercase
l = string.ascii_lowercase
d = string.digits
s = string.punctuation

p = [
    random.choice(u),
    random.choice(l),
    random.choice(d),
    random.choice(s)
]

x = u + l + d + s

while len(p) < a:
    p.append(random.choice(x))

random.shuffle(p)

print("Generated Password")
print("".join(p))