'''
function:
Reuable block of code that can be invoked/called avoids rewritting the code

Builtin functions:
int()
tuple()
....


user defined function:
function which are created by the user

Simple/genral 
'''
# Simple function
'''def Greeting():
    print('Hello world')

Greeting()  '''  

# Function with return statement 
'''def Greetings():
    return 'Hello world' ## return statemant should the end the block
    

op=Greetings()
print(op)
print(Greetings())'''

# function with parameters / argguments
'''def add(a,b): ## formal arrgumets
    return a+b

op=add(10,20) ## Actual arrguments
print(op)'''

# Function with multiple return statements
'''def math(a,b):
    sum=a+b
    diff=a-b
    pro=a*b
    div=a//b
    mod=a%b
    return sum,diff,pro,div,mod

op=math(10,2)'''

# Ways to assign arrguments

'''def demo(a,b,c):
    return a+b+c

op1=demo(10,20,30) ##positional arrguments
print(op1)

op2=demo(c=10,b=30,a=20) ## Keyword arrguments
print(op2)'''

# Default arrguments:
'''def add(a=1,b=1,c=1):
    return a+b+c

op1=add()
print(op1)
op2=add(10)
print(op2)
op3=add(10,20)
print(op3)
op4=add(10,20,30)
print(op4)'''

# Mixed arrguments dicalaration
'''def add(a,b,c):
    return a+b+c

print(add(10,30,c=20))'''

# Function with postion only arrguments
'''def add(a,b,c,/):
    return a+b+c

op=add(10,20,30)
print(op)'''


# function with keyword only arrguments
'''def add(*,a,b,c):
    return a+b+c

print(add(c=10,b=20,a=30))'''

# function with mixed keyword and positional arrguments
'''def add(a,b,c,/,*,e,d,f):
    return a+b+c+d+e+f

op=add(1,2,3,d=10,e=11,f=12)
print(op)'''


 