class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __add__(self, o):
        return Point(self.x + o.x, self.y + o.y)


a = int(input("Enter x1: "))
b = int(input("Enter y1: "))

c = int(input("Enter x2: "))
d = int(input("Enter y2: "))

p1 = Point(a, b)
p2 = Point(c, d)

p3 = p1 + p2

print("Point 1 =", p1)
print("Point 2 =", p2)
print("Sum =", p3)