"""" In this section we are going to make a class which will define the complex numbers and will also add two complex numbers
according to the rule of addition of complex numbers such that real part is added to the real part and imaginary part is added
to the imaginary part

   
   
          """

class Complex:
    def __init__(self,real_part,img_part):
        self.real_part = real_part
        self.img_part = img_part
    def get_complex_number(self):
        print(self.real_part ," + i",self.img_part)
    def add(self,num):
        ## this num is also the complex number defined by this Complex class only
        final_real_part = self.real_part + num.real_part
        final_img_part = self.img_part + num.img_part
        return Complex(final_real_part,final_img_part)
    
num1 = Complex(1,2) ## defining first complex number
num2 = Complex(2,3) ## defining second complex number
num1.get_complex_number() ## printing first complex number
num2.get_complex_number() ## printing second complex number

added_number = num1.add(num2)
added_number.get_complex_number() ## printing the added complex number

## here actually we will understand the concept of plymorphism
## if i try to do
##print(num1+num2) ## the system will throw the error
## because '+' operator is not defined for my custom Complex number
## so here i will change 'add' to '__add__' so that  when i will use + 
## it will mean a.__add__(b) 
## initially i was doing a.add(b) now i am doing a.__add__(b)


class Complex:
    def __init__(self,real_part,img_part):
        self.real_part = real_part
        self.img_part = img_part
    def get_complex_number(self):
        print(self.real_part ," + i",self.img_part)
    def __add__(self,num):
        ## this num is also the complex number defined by this Complex class only
        real_number = self.real_part + num.real_part
        img_number = self.img_part + num.img_part
        return Complex(real_number,img_number)
    
    def __sub__(self,num):
        real_number = self.real_part - num.real_part
        img_number = self.img_part - num.img_part
        return Complex(real_number,img_number)

print("\n\n")
num1 = Complex(1,2) ## defining first complex number
num2 = Complex(2,3) ## defining second complex number
num1.get_complex_number() ## printing first complex number
num2.get_complex_number() ## printing second complex number

num3 = num1 + num2 ## it means num1.__add__(num2) 
## and inside __add__function  we can write any logic that logic will be considered as '+' operator
## that is why '+' is different for integers,lists,strings this logic is the main reason behind them
num3.get_complex_number()
num4 = num1 - num2
num4.get_complex_number()



