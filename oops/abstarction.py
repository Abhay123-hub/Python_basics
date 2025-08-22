""" Abstraction means hiding the implementation details of a class and only showing the essential 
fetaure to the user 
    """

class Car:
    def __init__(self):
        self.acc = False
        self.brk = False
        self.clutch = False
    def start(self):
        self.acc = True
        self.brk = True
        self.clutch = True
        print("Car got started")
## as we define 

car = Car()
car.start()