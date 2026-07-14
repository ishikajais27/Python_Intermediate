class Vehicle:


    def __init__(self,brand):

        self.brand=brand



    def fuel_type(self):

        return "Petrol"



class ElectricCar(Vehicle):


    def fuel_type(self):

        return "Electricity"




a=ElectricCar("Tesla")


print(a.brand)

print(a.fuel_type())