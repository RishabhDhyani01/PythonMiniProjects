class Account:
    def __init__(self,bal,accno):
        self.bal = bal
        self.accno = accno

    def debit(self,amt):
        self.amt = amt
        self.bal-=amt
        print("Rs.",self.amt,"debited from your account")
        print("Remaining balance in accno.",self.accno,"is Rs.",self.bal)

    def credit(self,amt):
        self.amt = amt
        self.bal+=amt
        print("Rs.",self.amt,"credited to your account")
        print("Remaining balance in accno.",self.accno,"is Rs.",self.bal)    
 
    def balance(self):
        print("Account Balance = Rs.",self.bal)

a1 = Account(100000,"12345XXXXXX")
a1.debit(10000)
a1.debit(4000)
a1.credit(17000)
a1.balance()


