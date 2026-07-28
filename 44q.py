from dataclasses import dataclass


@dataclass
class Book:
    title: str
    author: str
    pages: int


a = input("Enter Book Title: ")
b = input("Enter Author Name: ")
c = int(input("Enter Number of Pages: "))

x = Book(a, b, c)

print("\nBook Object")
print(x)