'''
tuple def:

'''
'''t=(1,12.34,True,12+9j,'james',1)
print(type(t))
print(t[0])
print(t[-1])'''

# t=tuple('python')
# print(t)
# t1=()
# print(type(t1))
# t2=(3,)
# print(type(t2))

t=1,2,3,4,5,6
print(type(t))
a,b,*c=t
print(a)
print(b)
print(c)