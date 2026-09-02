'''
poly=many
morphisum= forms
one name many forms
'''
'''print(10+20)
print('hello'+'world')'''

'''range(11)
range(1,11)
range(1,11,2)'''

'''class parent:
    def display(self):
        print('This is a parent class')

class child(parent):
    def display(self):
        print('this is child class')


def family(mem):
    mem.display()

p=parent()
c=child()

family(p)
family(c)
# Ducktyping

class Duck:
    def talk(self):
        print('Duck talks')
    def walk(self):
        print('Duck walks')

class Dog(Duck):
    def talk(self):
        print('Dog talks')
    def walk(self):
         print('Dog walks')

def person(pet):
    pet.talk()
    pet.walk()

D=Duck()
d=Dog()

person(d)
person(D)'''

'''class outter:
    def __init__(self):
        self.I=self.inner()
    def display(self):
        print('This is a outter class')
        self.I.show()
    class inner:
        def show(self):
            print('This is a inner class')  

O=outter()
O.inner().show()'''
