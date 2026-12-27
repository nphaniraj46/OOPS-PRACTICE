class BankAccount:
    def __init__(self,owner,balance,pin):
        self.owner=owner
        self._balance=balance #This _ means we need to access this attribute through methods only
                                #we can access this _ attributes any where unlike this __
        self.__pin=pin
    def deposit(self,amount):
        if amount<=0:
            return 'Invalid input'
        self._balance+=amount

    def withdraw(self,amount):
        if amount>self._balance:
            return f'You only have this {self._balance} much amount in your bank account but you entered {amount} money'
        self._balance-=amount
        return self._balance
    def get_balance(self,entered_pin):
        if self.__pin!=entered_pin:
            return 'Enter Correct ATM Password dude'
        return f' Your available balance is {self._balance}'
acc1=BankAccount('Phani',5000,1234)
#print(acc1.owner)
#print(acc1.__balance)
#print(acc1._balance)    #we can access this _(single underscore attributes) but not explicitly outside we need to use them insde a method


#print(acc1._BankAccount__pin) #we can access private variables like this 

#print(acc1.__dict__) #Even here we can see this private variables       


#print(acc1.deposite(2000)) this gives none because we didnt returning anything
acc1.deposit(2000)
acc1.deposit(1000)

#print(acc1.get_balance(1234)) 
#acc1.withdraw(79999)
#rint(acc1.get_balance(1234))


print(acc1.deposit(0))

print(acc1.withdraw(8000))

print(acc1.get_balance(1111))

print(acc1.get_balance(1234))