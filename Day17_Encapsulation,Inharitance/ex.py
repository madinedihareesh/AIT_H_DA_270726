'''
Public static void main{
    block of code 
}

Private
protected

Access Spacifiers
'''

class Student:
    def __init__(self):
        self.name='Hemasai'
        self._project='AI'
        self.__value=1000000

    def get_value(self):
        print(self.__value)    

    def set_value(self,input):
        self.__value=input
        print(self.__value)    

s=Student()
s.get_value()
s.set_value(200000)
s.get_value()
