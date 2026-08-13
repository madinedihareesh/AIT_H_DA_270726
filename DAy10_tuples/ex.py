'''
oprations with sub script oparator
'''
'''t=(1,2,3,4,5,6,7,8,9,10)
t1=t[0:3]
print(t1)'''

'''
oparations on tuple with oparators
'''
'''t=(1,2,3)
t1=(4,5,6)
print(t+t1)
print(t*3)'''

# print(dir(tuple))

t=(1,2,3,4,5,6,7,8,9,10)
# for i in t:
#     print(i)
# print(len(t))

print(sum(t))
print(min(t))
print(max(t))

# l=[1,2,3,4,5,6,7,8,9,10]

# t=tuple([x for x in range(1,11)])
# print(t)

t=(*(x**2 for x in range(1,11)),)
print(t)

s={x for x in range(1,11)}
print(s)


