"""""Define a circle class to create a circle with radius r using constructor .Define an Area() method of the class
which clacultes the area of the circle.
Define Parimeter() method of the class which allows you to calculate the perimeter of the circle.
         """
class Circle:
    def __init__(self,radius):
        self.radius = radius
    def get_area(self):
        print("Area of the circle is: ",3.14*((self.radius)**2))
    def get_parimeter(self):
        print("The parameter of the circle is: ",2*3.14*self.radius)

circle = Circle(21)
circle.get_area()
circle.get_parimeter()