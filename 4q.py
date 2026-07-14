a = input("Enter first string: ")
b = input("Enter second string: ")

if sorted(a.lower()) == sorted(b.lower()):
    print("Anagram")
else:
    print("Not Anagram")