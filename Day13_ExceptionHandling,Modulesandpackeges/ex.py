def add(a,b):
    return a-b

'''
Type error
Value Error
Zero Division Error
Name Error
Key Error
Index Out of range error
'''
'''
try
except
else
fanally
'''



try:
    a=int(input('Enter a variable value: '))
    b=int(input('Enter b variable value: '))
    c=a/b
    
except Exception as e:
    raise ZeroDivisionError
else:
    print(c)    
finally:
    print('This is the end of the program')    
   


