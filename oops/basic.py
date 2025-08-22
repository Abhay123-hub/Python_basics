""""  class is a blue print for creating the objects.
consider like in a factory you are manufacturing cars before maufacturing we make the design of the car
such that all the cars which will be manufactured will have same properties like color,engine,inetrior design,spped etc.
so class is like creating design of car and object is like actually manufacturing the car


       """

class Car:
    color = 'blue'
## here i have created the blueprint or design based
## on this blue print i can actually create the object
## here color of all the cars will be blue

car1 = Car()
print(car1.color)
## if my make another car
car2 = Car() ## this is the oops object
print(car2.color)
print(car1)