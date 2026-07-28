class Database:
    a = None

    def __new__(cls):
        if cls.a is None:
            cls.a = super().__new__(cls)
        return cls.a


x = Database()
y = Database()

print("First Object ID =", id(x))
print("Second Object ID =", id(y))

if x is y:
    print("Only One Instance Exists")
else:
    print("Different Objects")