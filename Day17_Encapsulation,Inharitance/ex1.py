'''
Simple inharitance
Multiple
multilevel
Hirachical
Hybrid
'''
class Parent:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def Role(self):
        print('He is a Govt Employee')

class Child(Parent):
    def __init__(self, name, age,sonname):
        super().__init__(name, age)
        self.sonname=sonname

    def study(self):
        print(f'{self.sonname} is studing 2nd class')

c=Child('chirangivee',70,'ramcharn')
print(c.name)
print(c.age)
print(c.sonname)
c.study()
c.Role()
            