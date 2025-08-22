"""A class method is bound to the class and receives the class as an implicit first argument
Note: Static method can't access or modify class state or generally for clarity  
  """

class A:
    name = "Hello" ## class attribute
    def __init__(self):
        pass
    def change_name(self,name):
        self.name = name
        

obj = A()
obj.change_name("world")
print(obj.name)
print(A.name)

## here i want to change the class attribute 'name'
## i cannot do this using instance method
## i need to use class method
## in instance method we pass object as self
## but in class method we send class as cls
## this cls has the capability to change the class attributes
## which instance method could nver do in their entire life

## let us make the class method and do the same task as above

class A:
    name = "Hello" ## class attribute
    def __init__(self):
        pass
    @classmethod
    def change_name(cls,name):
        cls.name = name
        

obj = A()
obj.change_name("world")
print(obj.name)
print(A.name)
## this is the power of class method in object oriented programming language
