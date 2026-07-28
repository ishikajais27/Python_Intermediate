a = int(input("Enter Height: "))

for i in range(1, a + 1):

    for j in range(a - i):
        print(" ", end="")

    for j in range(2 * i - 1):

        if i == a or j == 0 or j == 2 * i - 2:
            print("*", end="")
        else:
            print(" ", end="")

    print()