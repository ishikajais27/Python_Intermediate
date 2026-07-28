import csv

a = input("Enter Input CSV File Name: ")
b = input("Enter Output CSV File Name: ")

s = 0
c = 0
d = []

with open(a, "r", newline="") as f:
    r = csv.reader(f)

    for i in r:
        d.append(i)

        if i[0] != "Name":
            s += float(i[1])
            c += 1

if c > 0:
    avg = s / c
else:
    avg = 0

with open(b, "w", newline="") as f:
    w = csv.writer(f)

    for i in d:
        w.writerow(i)

    w.writerow([])
    w.writerow(["Average Salary", avg])

print("Average Salary =", avg)
print("New CSV File Created Successfully")