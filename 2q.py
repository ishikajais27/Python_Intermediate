a = {"x": 10, "y": 20}
b = {"y": 30, "z": 40}

c = a.copy()

for k, v in b.items():
    c[k] = c.get(k, 0) + v

print(c)



c = {}

for k in a:
    c[k] = a[k]

for k in b:
    if k in c:
        c[k] = c[k] + b[k]
    else:
        c[k] = b[k]

print(c)