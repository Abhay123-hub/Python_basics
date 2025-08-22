""""Create a class called order which stores item and its price .use Dunder __gt__() to convey that
order1>ordre2 if price of order1 > price of order2   
    """

class Order:
    def __init__(self,item,price):
        self.item = item
        self.price = price
    def item(self):
        return self.price
    def __gt__(self,order2):
        if self.price > order2.price:
            print(f"order of {self.item} is more than order of {order2.item} ")
        else:
            print(f"order of {self.item} is lesser than order of {order2.item} ")
           
ord1 = Order("machine",100)
ord2 = Order("mouse",500)

ord1 > ord2 ## it means ord1.__gt__(ord2) 
## both the logic same  