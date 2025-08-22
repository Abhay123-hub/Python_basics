class Student:
    section = 10 ## i wnat to keep section same for all studnents

    def __init__(self,name,marks,section): ## constructor of the class
        print("preparing database for students")
        self.name = name
        self.marks = marks
        self.section = section
        ## here what actually i am doing
        ## self is reprsenting the class object itself
        ## i am putting this name variable inside the class object with object.name
        ## so whenever i initialize the class i need to give this variable name 
        ## and i can access that varaible at any time when i define the object using the class
s1 = Student("Abhay",100,9)
print(s1.name,s1.section,s1.marks)
s2 = Student("Raj",90,8)
print(s2.name,s2.section,s2.marks)
print(Student.section)


