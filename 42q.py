class CPU:
    def show(self):
        print("Intel i7 Processor")


class RAM:
    def show(self):
        print("16 GB RAM")


class Computer:
    def __init__(self):
        self.c = CPU()
        self.r = RAM()

    def details(self):
        self.c.show()
        self.r.show()


x = Computer()

print("Computer Details")
x.details()