a = input("Enter File Name: ")

with open(a, "r") as f:
    t = f.read()

l = len(t.splitlines())
w = len(t.split())
c = len(t)

print("Total Lines =", l)
print("Total Words =", w)
print("Total Characters =", c)