a = list(map(int,input("Enter numbers: ").split()))

b = {}

c = []


for x in a:

    if x in b:

        if b[x] == 1:
            c.append(x)

        b[x] += 1

    else:

        b[x] = 1


print("Duplicates:",c)