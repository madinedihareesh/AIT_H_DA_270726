'''
iterator
genarator
decorator
'''

'''l=[1,2,3,4,5]

it=iter(l)
print(next(it))
print(next(it))
print(next(it))
print(next(it))
print(next(it))
print(next(it))'''

'''def gen():
    yield 1
    yield 2
    yield 3

for i in gen():
    print(i)'''

'''def gen():
    for i in range(1,11):
        yield i
res=gen()
print(next(res))      
print(next(res))      
print(next(res))      
print(next(res))      
print(next(res))      
print(next(res))      
print(next(res))      
print(next(res))      
print(next(res))      
print(next(res))'''      


def MyDecor(f):
    def wrapper():
        print('*'*10)
        f()
        print('*'*10)
    return wrapper

@MyDecor
def greetings():
    print('hello world')

greetings()

   