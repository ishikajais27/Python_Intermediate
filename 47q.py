import re

a = input("Enter Text: ")

p = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"

e = re.findall(p, a)

print("Email Addresses Found")
print(e)