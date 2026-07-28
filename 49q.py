import os

a = input("Enter Folder Path: ")

print("Text Files Found\n")

for r, d, f in os.walk(a):
    for i in f:
        if i.endswith(".txt"):
            print(os.path.join(r, i))