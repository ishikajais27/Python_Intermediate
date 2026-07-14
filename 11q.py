a = {"a":1,"b":2}
b = {"b":3,"c":4}

c = a.copy()

for k,v in b.items():

    if k in c:
        c[k] = [c[k],v]

    else:
        c[k] = v


print(c)