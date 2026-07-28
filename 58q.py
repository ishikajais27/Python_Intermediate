import re

a = input("Enter Email Address: ")

p = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'

if re.match(p, a):
    print("Valid Email")
else:
    print("Invalid Email")