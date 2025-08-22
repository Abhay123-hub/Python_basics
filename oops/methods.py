class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
    def welcome(self):
        print("welcome,",self.name)
    def get_marks(self):
        return self.marks

## now creating the object of the class
s1 = Student("Abhay",100)
s1.welcome()
print(s1.get_marks())