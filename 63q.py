def encrypt(a, b):

    s = ""

    for i in a:

        if i.isupper():
            s += chr((ord(i) - 65 + b) % 26 + 65)

        elif i.islower():
            s += chr((ord(i) - 97 + b) % 26 + 97)

        else:
            s += i

    return s


a = input("Enter Message: ")
b = int(input("Enter Shift Value: "))

x = encrypt(a, b)

print("Encrypted Message")
print(x)