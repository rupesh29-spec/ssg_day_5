class grandpa():
    def land(self):
        print("i have land")
class father(grandpa):
    def money(self):
        print("i have money")
class mother():
    def cook(self):
        print("i have food")
class child(mother,father):
    def study(self):
        print("i have homework")
c=child()
c.land()
c.money()
c.cook()
c.study()