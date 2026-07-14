import string

s = input("Enter sentence: ")

a=""

for x in s.lower():

    if x not in string.punctuation and x!=" ":
        a+=x


if a == a[::-1]:
    print("Palindrome")

else:
    print("Not palindrome")