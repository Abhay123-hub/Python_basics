""""Define an Employee class with attributes role,department and salary.This class has ShowDetails() method.
Create an Engineer Class that inherits properties from employee and its own attrbutes name and age
   
   
       """
class Employee:
    def __init__(self,role,department,salary):
        self.role = role
        self.department = department
        self.salary = salary
    def ShowDeatils(self):
        print("role: ",self.role,"department: ",self.department,"salary: ",self.salary)

class Engineer(Employee):
    def __init__(self,name,age,role,department,salary):
        super().__init__(role,department,salary) ## inherited attributes from the parent class
        self.name = name
        self.age = age
    def get_details(self):
        print("name: ",self.name,"age: ",self.age)
    

## Engineer class is the child class from the Employee class
## or we can say that Engineer class is derived from the Employee Class
emp = Employee("machine learning engineer","Data Science Engineering",10000000)
emp.ShowDeatils()
engineer = Engineer("Abhay",22,"AI engineer","Data Science Engineering",10000000)
engineer.ShowDeatils()
engineer.get_details()


## i can also write the code in differnt way
class Employee:
    def __init__(self,role,department,salary):
        self.role = role
        self.department = department
        self.salary = salary
    def ShowDeatils(self):
        print("role: ",self.role,"department: ",self.department,"salary: ",self.salary)

class Engineer(Employee):
    def __init__(self,name,age):
        super().__init__("AI engineer","Data Science Engineering",10000000) ## i fixed the inmherited attributes
        self.name = name
        self.age = age
    def get_details(self):
        print("name: ",self.name,"age: ",self.age)
    

## Engineer class is the child class from the Employee class
## or we can say that Engineer class is derived from the Employee Class
emp = Employee("machine learning engineer","Data Science Engineering",10000000)
emp.ShowDeatils()
engineer = Engineer("Abhay",22)
engineer.ShowDeatils()
engineer.get_details()