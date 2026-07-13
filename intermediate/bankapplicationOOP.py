class Bankaccount:
    def __init__(self,name,balance,pin):
        self.name=name
        self._balance=balance
        self.__pin=pin
    def check_balance(self,pin):
        if pin==self.__pin:
            print("-"*20)
            print(f"account holder: {self.name}")
            print(f"Current Balance: {self._balance}")
            print("-"*20)
        else:
            print("Wrong pin....\n Enter again")
    def deposit(self,amount):
        if amount>0:
            self._balance+=amount
            print(f"₹{amount} Amount deposited successfully")
        else:
            print("Amount must be greater than zero.x")
    def withdraw(self,amount,pin):
        if amount>0:
            if pin==self.__pin:
                if self._balance>=amount:
                    self._balance-=amount
                    print("Amount withdraw sucessfully")
                else:
                    print("Insuffecient funds")
            else:
                print("wrong pin....\n Enter again")
        else:
            print("Amount must be greater than zero.")
acc1=Bankaccount("partha",10000,1561)
acc1.check_balance(1561)
acc1.deposit(5000)
acc1.check_balance(1561)
acc1.withdraw(1300,1561)
acc1.check_balance(1561)
