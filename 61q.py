a = int(input("Enter Number of Rows: "))

p = []

for i in range(a):

    r = [1]

    if i > 0:
        for j in range(1, i):
            r.append(p[i - 1][j - 1] + p[i - 1][j])

        r.append(1)

    p.append(r)

print("Pascal Triangle")

for i in p:
    print(*i)