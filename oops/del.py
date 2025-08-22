class Student:
    def __init__(self,name):
        self.name = name
    def get_name(self):
        print(f"The name of the student is {self.name}")
s1 = Student("Abhay")
print(s1.name)
del s1.name
print(s1) ## this is the object of Student class
del s1
print(s1) ## the system will throw the error
