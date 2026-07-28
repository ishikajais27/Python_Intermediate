class Flyer:
    def fly(self):
        print("Flying...")


class Swimmer:
    def swim(self):
        print("Swimming...")


class Duck(Flyer, Swimmer):
    pass


x = Duck()

x.fly()
x.swim()

print("\nMethod Resolution Order")

for i in Duck.__mro__:
    print(i)