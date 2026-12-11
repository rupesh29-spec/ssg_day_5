
class shape():
    def area(self):
        print("side*side")
        pass
class square(shape):
    def __init__(self,side):
        self.side=side
    def area(self):
        print(self.side*self.side)
class rectangle(shape):
    def __init__(self,length,breadth):
       self.length=length
       self.breadth=breadth
    def area (self):
        print(self.length*self.breadth)
s1=square(10)
s2=rectangle(20,10)
s1.area()
s2.area()