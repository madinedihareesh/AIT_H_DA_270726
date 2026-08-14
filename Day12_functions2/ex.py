from functools import reduce
'''
Function with variable length postional argguments
'''
'''def add(*args):
    res=0
    for i in args:
        res+=i
    return res    

op=add(1,2,3,4,5,6)
print(op) 
op1=add(10,20)  
print(op1) '''

# function with variable length keyword argguments
'''customers=[]
def personinfo(**kwargs):
    data={}
    for i in kwargs:
         data.update({i:kwargs[i]})
    customers.append(data)

personinfo(name='james',age=21,loc='HYD')
print(customers) 
personinfo(name='jason',age=22,loc='BNG')
print(customers) '''    

# Nested Functions
# invokeing the inner function
'''def outter():
    print('+'*10)
    def inner():
        print('Hello World')
    inner()
    print('+'*10)

outter()'''

# returning the inner function
'''def outter():
    print('+'*10)
    def inner():
        print('Hello world')
    return inner   

op=outter() 
op()'''

# clousers
'''
if inner function have the ability to use the outter function variable or paraments is clouser
'''
'''def outter():
    name='james'
    def inner():
        print(f'hello {name}')
    inner()

outter()'''

'''def outter(a,b):
    def inner():
        sum= a+b
        return sum
    return inner()

op=outter(10,20)
print(op)'''

# Higher order function:

'''def greeting(f):
    print('+'*10)
    f()
    print('+'*10)
# call back function
def name():
    print('Hello james')

greeting(name)   ''' 


# lamda function:

res=(lambda x:x**2)(2)
print(res)

l=[1,2,3,4,5,6]

def sqrt(a):
    return a**2

op=map(lambda x:x**2,l)
for i in op:
    print(i)
