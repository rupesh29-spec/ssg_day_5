class dog():
    def sound(self):
        print("bark")
class cat():
    def sound(self):
        print("meow")
def anisou(an):
    an.sound()
d=dog()
c=cat()
anisou(c)
anisou(d)