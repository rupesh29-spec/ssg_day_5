class human():
    def skill(self):
        print("i can do anything")
class work(human):
    def product(self):
        print("i can create product")
class ability(human):
    def time(self):
        print("i can save time")
w=work()
a=ability()
a.time()
a.skill()
w.product()
w.skill()