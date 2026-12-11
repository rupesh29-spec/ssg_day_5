class vehical():
    def road(self):
        print("travel on road")
class car(vehical):
    def movement(self):
        print("we can travel")

class bmw(car):
    def brand(self):
        print("nice car")
class audi(car):
    def brand1(self):
        print("some what good car")
b=bmw()
a=audi()
a.brand1()
a.road()

b.brand()
b.movement()
b.road()