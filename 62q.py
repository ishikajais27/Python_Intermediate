import math


class Circle:

    def __init__(self, r):
        self.r = r

    @property
    def area(self):
        return math.pi * self.r * self.r


a = float(input("Enter Radius: "))

c = Circle(a)

print("Area =", c.area)

b = float(input("Enter New Radius: "))

c.r = b

print("Updated Area =", c.area)