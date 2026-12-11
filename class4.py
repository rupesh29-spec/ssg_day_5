class car():
    def vehical(self):
        print("a mode of transport")
class bmw(car):
    def vehical(self):
        super().vehical()
        print("a good car")
class ktm(car):
    def vehical(self):
        super().vehical()
        print("nice bike")
k=ktm()
b=bmw()
b.vehical()
k.vehical()
