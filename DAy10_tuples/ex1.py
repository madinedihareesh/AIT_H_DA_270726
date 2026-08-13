'''
def:

'''
# d={1:'one','one':1,'l':[1,2,3,4,5],12.34:'float','f':12.54,12+9j:'Complex'}
# d[1]='Ace'
# print(d)

'''l=[1,2,3,4,5]
l1=['one','two','three','four','five']
d=dict(zip(l,l1))
print(d)

l2=[(1,'one'),(2,'two'),(3,'three'),(4,'four'),(5,'five')]
d1=dict(l2)
print(d1)

d2= dict(enumerate(range(1,5),1))
print(d2)


print(d.items())
d.pop(5)
print(d)
d.popitem()
print(d)
d.update({3:'five'})
print(d)

d3=d.fromkeys([1,2,3,4,5,6,7])
print(d3)

print(d.setdefault(1,'Ace'))
print(d)'''

l=[(1,'One'),(2,'two'),(3,'three'),(4,'four'),(5,'five')]
l1=[1,2,3,4,5]
l2=['One','two','three','four','five']

d={x:y for x,y in l}
print(d)

d1={x:y for x,y in enumerate(l2,1)}
print(d1)

d2={x:y for x,y in zip(l1,l2)}
print(d2)