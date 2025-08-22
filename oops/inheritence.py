""""Inheritance
when one class(child/derived) derives the properties and methods of another class(parent/base)
                 
                 """
class Car:
    color = "black"
    def __init__(self):
        pass
    @staticmethod
    def start():
        print("car started...")
    @staticmethod
    def stop():
        print("car stopped...")
## now i will use the above class as my Base Class

## let us create the child class using the above class as parent class or Base Class

class Toyota(Car):
    color = "white"
    def __init__(self,name):
        self.name = name
    @staticmethod
    def start():
        print("car starts")
    def get_name(self):
        print(f"The name of the car is {self.name}")

## the child class can inherit the attributes and methods of the parent class
## along with it child class will have ots own methods 

car1 = Toyota("fortuner")
car2 = Toyota("prius")
car1.get_name()
print(car1.name)
car1.start()
car1.stop()
print(Car.color)
car2.get_name() 
car2.start()
car2.stop()
print(car2.color)