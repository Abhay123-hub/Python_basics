"""  we use property decorator @property on any method in the class to 
use the method as a property"""

class Student:
    def __init__(self,math,physics,chemistry):
        self.math = math
        self.phyics = physics
        self.chemistry = chemistry
        self.avg_marks = (self.math+self.phyics+self.chemistry)/3

obj = Student(100,100,100)
print(obj.avg_marks)
obj.math = 80
print(obj.avg_marks)

## here i changed the math marks ,so according to that average marks should be changed
## but there is no effect on the average marks
## because the variable storing the average marks in above class is fixed
## for this we need to define a new method percentage
## let us see how does it work

class Student:
    def __init__(self,math,physics,chemistry):
        self.math = math
        self.phyics = physics
        self.chemistry = chemistry
        
        
    def get_average_marks(self):
        self.average=  (self.math+self.phyics+self.chemistry)/3

obj = Student(100,100,100)
obj.get_average_marks()
print(obj.average)
obj.math = 80
obj.get_average_marks()
print(obj.average)

## to get the actual average marks we need to call a sperate method
## so we can skip this task by using property decortaor
## inside property decortaor method,those variables are which are not fixed



## usiing the @property decorator means converting that method into attribute
## with the name same as of method
## we basically do this for attributes which are not fixed like average of marks
## the average marks will change if any of the subject marks get changed

class Student:
    def __init__(self,math,physics,chemistry):
        self.math = math
        self.phyics = physics
        self.chemistry = chemistry
        
        
    @property
    def average(self):
        return (self.math+self.phyics+self.chemistry)/3
    

obj = Student(100,100,100)
##obj.get_average_marks() ,now we can skip this part
print(obj.average)
obj.math = 80
##obj.get_average_marks() ,now we can skip this part
print(obj.average)