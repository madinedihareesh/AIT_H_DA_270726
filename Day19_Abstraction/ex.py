'''
Concrete method
Abstract method
Concrete class
Abstracte class
Interface class
'''

from abc import ABC,abstractmethod 


'''class Parent(ABC):
    def dispaly(self):
        print('This is a concrete method')
    @abstractmethod
    def show(self):
        pass    

class Child(Parent):
    def project(self):
        print('This is a child class')
    def show(self):
        print('This method is a abstract method completed in child class')    


c=Child()
c.dispaly()
c.show()

print(Child.mro())'''


class BankingProcess(ABC):
    def __init__(self):
        self.name='Python Bank'
        self.IFSC='PY0001'
        print('''****Welcome to python Bank****''')

    def withdraw(self):
        pass
    def Diposite(self):
        pass
    def Check_Bal(self):
        pass

class Customer(BankingProcess):
    def __init__(self):
        self.cname=input('Enter your cname: ')
        self.cusername=input('Enter your cusername: ')
        self.password=input('Enter your password: ')
        self.cpassword=input('Confirm Password: ')
        if self.password== self.cpassword:
            self.Balance=int(input('Enter the balance: '))
        else:
            print('Password didn\'t match')

    def withdraw(self,wamount):
        if wamount>0:
            if wamount<self.Balance:
                self.Balance-=wamount
                print('Withdrawl successfull')
            else:
                print('Insufficent Funds')
        else:
            print('please enter amount grater than Zero')

    def Diposite(self,damount):
        if damount>0:
            self.Balance+=damount
            print('Diposite successfull')
    def Check_Bal(self):
        print(f'your current account Balance is {self.Balance}') 


c1=Customer()
c1.withdraw(3000)
c1.Check_Bal()
c1.Diposite(5000)
c1.Check_Bal()
               
                            

        
                

