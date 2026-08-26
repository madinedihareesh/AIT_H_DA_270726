'''
multiple
multilevel
hyraical
hybried
'''
# multiple inharitance
'''class Father:
    def display(self):
        print('This is a father\'s method')

class Mother:
    def show(self):
        print('This is a Mother\'s method')

class Child(Father,Mother):
    def project(self):
        print('This is a Child\'s method')


c=Child()
c.project()
c.display()
c.show() '''              

# Multi-level Inharitance
'''class Grand:
    def display(self):
        print('This is a grand parent class')

class parent(Grand):
    def show(self):
        print('This is aparent class')

class Child(parent):
    def project(self):
        print('This is a child class')

c=Child()
c.project()
c.show()
c.display()'''

# Hirarical

'''class Father:
    def car(self):
        print('This is a Father\'s car')

class child1(Father):
    def party(self):
        print('Today i am going to party i need the car')

class child2(Father):
    def party(self):
        print('Tommorow i am groing i need car tomorrow') 

c1=child1()
c2=child2()
c1.party()
c1.car()
c2.party()
c2.car()'''


'''class A:
    def display(self):
        print('This is \'A\'s class')

class B(A):
    def display1(self):
        print('This is \'B\'s class')

class C(A):
    def display2(self):
        print('This is \'C\'s class')   

class D(B,C):
    def display3(Self):
        print('This is \'D\'s class')

print(D.mro())'''        