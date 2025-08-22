## just like we make private attributes we can also make private methods(functions)
## these private methods will be such that you cannot access these private methods 
## from outside the class
## But you can always access the priavte attributes or methods within the class
## there is no problem with this

class Account:
    def __init__(self,account_number,account_password):
        self.account_number = account_number ## public attribute
        self.__account_password = account_password ## priavte attribute
    def get_password(self):
        print(f'The account password is {self.__account_password}')
    
acc = Account("123",456)
print(acc.account_number)
##print(acc.__account_password)
## you can get account password by using this hack
acc.get_password()  

### let us make priavte method(python function)
class Account:
    def __init__(self,account_number,account_password):
        self.account_number = account_number ## public attribute
        self.__account_password = account_password ## priavte attribute
    def __getpassword(self):
        print(f'The account password is {self.__account_password}')
acc = Account("123",456)
print(acc.account_number)
acc.__getpassword()  