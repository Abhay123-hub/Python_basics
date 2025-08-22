""""  Multi Level Inheritance means when child class is derived from a base class
that child class can also be made parent class of another class.same thing we can continue n number of times
         """

class Car:
    def __init__(self):
        pass
    @staticmethod
    def start():
        print("Car gets started...")
    @staticmethod
    def stop():
        print("Car gets stopped...")

class Toyota(Car):
    def __init__(self,color):
        self.color = color
    def get_color(self):
        print(f"The color of the car is {self.color}")

class Fortuner(Toyota):
    def __init__(self,color,type):
        ## this color is the attribute of the parent class
        ## i need to define this thing seprately inside the child class
        ## so that i can use the object attributes of parent class inside the child class
        super().__init__(color)
        self.type = type
    def get_type(self):
        print(f"The car is a {self.type} car")


obj1 = Toyota("black")
obj1.start()
obj1.stop()
obj1.get_color()
print(obj1.color)
obj2 = Fortuner("black","electric")
obj2.start()
obj2.stop()
obj2.get_color()
obj2.get_type()