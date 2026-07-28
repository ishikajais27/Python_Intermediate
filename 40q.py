import math
from abc import ABC, abstractmethod


class Shape(ABC):

    @abstractmethod
    def area(self):
        pass


class Circle(Shape):
    def __init__(self, r):
        self.r = r

    def area(self):
        return math.pi * self.r * self.r


class Square(Shape):
    def __init__(self, s):
        self.s = s

    def area(self):
        return self.s * self.s


print("1. Circle")
print("2. Square")

c = int(input("Enter Choice: "))

if c == 1:
    r = float(input("Enter Radius: "))
    x = Circle(r)
else:
    s = float(input("Enter Side: "))
    x = Square(s)

print("Area =", x.area())