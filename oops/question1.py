""""Create a student class that takes name , marks of three subjects as arguments in constrcutor
.then create a method(function) to find the avearge of these numbers
        """

class Student:
    def __init__(self,first_subject,second_subject,third_subject,first_subject_marks,second_subject_marks,third_subject_marks):
        self.first_subject = first_subject
        self.second_subject = second_subject
        self.third_subject = third_subject
        self.first_subject_marks = first_subject_marks
        self.second_subject_marks = second_subject_marks
        self.third_subject_marks = third_subject_marks
    
    def get_average_marks(self):
        avg = (self.first_subject_marks+ self.second_subject_marks+ self.third_subject_marks)/3
        return avg


s1 = Student("math","physics","chemistry",90,80,70)
print(s1.get_average_marks())


## the above task can  also be done in this way

class Student2:
    def __init__(self,name,marks_list):
        self.name = name
        self.marks_list = marks_list
    def avg_marks(self):
        sum = 0
        for i in self.marks_list:
            sum+=i
        print("hi",self.name,"your average marks are",sum/len(self.marks_list))

s2 = Student2("abhay",[90,80,70]) ## this is oops object created from the class
s2.name = "Abhay Thakur"
s2.avg_marks()
        
