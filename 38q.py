class Pizza:
    def __init__(self, p):
        self.price = p

    @classmethod
    def margherita(cls):
        return cls(199)

    @staticmethod
    def validate_topping(t):
        h = ["tomato", "onion", "capsicum", "corn", "mushroom"]
        return t.lower() in h


x = Pizza.margherita()

print("Margherita Price =", x.price)

t = input("Enter Topping: ")

if Pizza.validate_topping(t):
    print("Healthy Topping")
else:
    print("Not Healthy")