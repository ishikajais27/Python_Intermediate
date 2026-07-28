import random

a = random.randint(1, 100)

print("Guess the Number (1-100)")
print("You Have 10 Attempts")

for i in range(1, 11):
    g = int(input(f"Attempt {i}: "))

    if g == a:
        print("Congratulations! Correct Guess")
        break

    elif g < a:
        print("Higher")

    else:
        print("Lower")

else:
    print("Game Over")
    print("Correct Number =", a)