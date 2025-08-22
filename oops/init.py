class student:
    name = "Abhay"
    def __init__(self):
        print(self)
        print("adding student data to the database")

## the __init__ will be executed when ever we will call the class student
## so what this self is here
## self is actually the object itself

s1 = student()
# print(s1)
# print(s1.name)
    