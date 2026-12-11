class payment():
    def pay(self):
        print("payment succcessfull")
        
class upi():
    def __init__(self,discount):
        self.discount=discount
    def pay(self):
        print(self.discount-(self.discount*0.1))
class cod():
    def __init__(self,confee):
        self.confee=confee
    def pay(self):
        print(self.confee+100)

i=int(input("enter the payment type:"))
u=int(input("enter the amount u:"))

if(i==0):
    
    j=upi(u)
    j.pay()
elif(i==1):
    
    k=cod(u)
    k.pay()
else:
    print("not eligible")