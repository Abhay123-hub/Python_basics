"""Private(like) attributes and methods
private attributes and methods are meant to be used only within the class and are
not accessiable from outside the class 
  
  """
class Account:
    def __init__(self,account_number,account_password):
        self.account_number = account_number
        self.account_password = account_password


acc = Account("123",234)
print(acc.account_number)
print(acc.account_password)
## since the password is very sensitive 
## i must use it as priavte attribute
## by default all the attributes are public attributes
## means we can access these attributes from outside
##we can make any public attribute the private attribute by putting __ in front of it
## for example i will write self.__account_number in place of self.account_number 
## in order to make it private attribute from the public attribute


class Account:
    def __init__(self,account_number,account_password):
        self.account_number = account_number
        self.__account_password = account_password


acc = Account("123",234)
print(acc.account_number)
print(acc.__account_password) ## for this line of code ,system will throw the error