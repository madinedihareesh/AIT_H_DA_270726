'''
class
object 
Encapsulation
Abstraction
Inharitance
Polymorphisum
'''

'''
class:
Group of propetiers and methods.It is also know as first class function.
we can create n no of object

__init__(constructor)
self
'''
'''students=[]
class Stundet:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def load_deatials(self):
        d={}
        d.update({'name':self.name,'age':self.age})
        students.append(d)  

pavan=Stundet('pavan',22)
pavan.load_deatials()
hemasai=Stundet('hamasai',21)
hemasai.load_deatials()
santhosh=Stundet('Santhosh',21)
santhosh.load_deatials()

print(students)'''

'''
class variables
instance variables
class methods
staric methods
instance methods
'''
class Sample:
    name='James'
    age=21

    def __init__(self):
        self.showcase='This is a instance variable'

    @classmethod
    def display(cls):
        print('Hello world')

    @staticmethod
    def show():
        print('Hi there!')  

    def project(self):
        print('this is a instance method')    


print(Sample.name)

Sample.display()
Sample.show()
Sample().project()
print(Sample().showcase)
