"""till here we have studied two type of inheritance one is simple inheritance and second is
multi-level inheritance. In simple Inheritance there is one parent class and one child class only
such that child class is derived from the parent class.
and second was Multi-level inheritance,In multi level Inheritance there is one single Parent class
,we get a child class using this parent class,that child class becomes parent class for another class
and we can continue this cycle until we get our response

Then there is multiple inheritance,here for one child class there can be more than one Parent class
and this child class will have all attributes nad methods of all its Parent classes


   """


class A:
    def __init__(self):
        pass
    @staticmethod
    def start():
        print("car gets started")
class B:
    @staticmethod
    def stop():
        print("car gets stopped")
## now i have defined two parent classes
## using these two Parent classes i will create a single child class
class C(A,B):
    @staticmethod
    def hello():
        print("hello world")

obj = C()
obj.start()
obj.stop()
obj.hello()