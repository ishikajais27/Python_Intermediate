class BankAccount:
    def __init__(self, b):
        self.__b = b

    def deposit(self, a):
        self.__b += a
        print("Amount Deposited Successfully")

    def withdraw(self, a):
        if a <= self.__b:
            self.__b -= a
            print("Amount Withdrawn Successfully")
        else:
            print("Insufficient Balance")

    def show(self):
        print("Current Balance =", self.__b)


a = float(input("Enter Initial Balance: "))
x = BankAccount(a)

while True:
    print("\n1. Deposit")
    print("2. Withdraw")
    print("3. Show Balance")
    print("4. Exit")

    c = int(input("Enter Choice: "))

    if c == 1:
        d = float(input("Enter Amount: "))
        x.deposit(d)
    elif c == 2:
        d = float(input("Enter Amount: "))
        x.withdraw(d)
    elif c == 3:
        x.show()
    else:
        break