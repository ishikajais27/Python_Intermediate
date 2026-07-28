import string

a = input("Enter Paragraph:\n")

a = a.lower()

for i in string.punctuation:
    a = a.replace(i, "")

w = a.split()

d = {}

for i in w:
    d[i] = d.get(i, 0) + 1

print("Word Frequency")

for k, v in d.items():
    print(k, ":", v)