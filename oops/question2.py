"""  create an Account Class with two attributes balance and account number.
create methods for debit,credit an dprinting the balance."""

class Account:
    def __init__(self,account_number,balance):
        self.account_number = account_number
        self.balance = balance
    def debit(self,amount):
            self.balance-=amount
            print(f"rs.{amount} was debited")
            self.check_balance()
    def credit(self,amount):
            self.balance+=amount
            print(f"rs.{amount} was credited")
            self.check_balance()
    def check_balance(self):
            print(f"The net balance in the user account {self.account_number} is: {self.balance}")
acc = Account("abc123",1000)
## i want to debit 100 rupee from my account
acc.debit(100)

## now i will credit 200 rupee in my account
acc.credit(200)
acc.debit(500)



