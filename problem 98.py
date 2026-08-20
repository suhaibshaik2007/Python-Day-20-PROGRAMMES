# CRAETE A CLASS ORDER WHICH STORES ITEM AND ITS PRICE USE DUNDER FUNCTION

class Order:
    def __init__(self,item,price):
        self.item = item
        self.price = price
    def __gt__(self, odr2):
        return self.price > odr2.price



odr1 = Order("Chips",20)
odr2 = Order("Biscuit",15)

print(odr1 > odr2)