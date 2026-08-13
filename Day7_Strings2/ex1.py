'''
List:
A mutable ordered collection of hetroginus elements,It can accpect Duplicates
'''
'''l=[12,34.5,True,12+9j,'AchieversIT',12,True]
print(id(l))
print(l)
l.append(15)
print(id(l))
print(l)'''

'''
Ways to create a list
'''
'''l=list('python')
print(l)
l1=list((1,2,3,4,5,6))
print(l1)
l2=list({1,2,3,4,5,6,7,8,9,10,1})
print(l2)
l3=[1]
print(l3)
l4=[]
print(type(l4))'''

'''
CURD splicing
'''
'''l=[1,2,3,4,5,6,7,8]
# l[0]=10
# print(l)
# creating list
l2=l[::-1]
print(l2)
l[0:0]=[10]
print(l)
l[10:10]=[9]
print(l)
l[1:4]=[11]
print(l)
l[2:2]=[1,2,3]
print(l)
print(l[0:4])
del(l[0])
print(l)'''

# print(dir(list))

'''
Adding
append
extend
insert

Deleting:
pop
clear
remove

finding:
index
count

sortting
sort

revense:
reverse

copying:
copy
'''
l=[1,2,3,4,1,5,6,2,7,9,8,10]
l.append(11)
print(l)

l.extend([12,13,11,14])
print(l)

l.insert(0,0)
print(l)

l.pop()
print(l)

l.remove(0)
print(l)


print(l.index(1))
print(l.count(1))

l.sort(reverse=True)
print(l)

'''
Deep copy
l1=l
print(id(l))
print(id(l1))

l1.pop()
print(l1)
print(l)
Hellow copy
'''
l2=l.copy()
print(id(l))
print(id(l2))

print(sum(l))
print(min(l))
print(max(l))


l.clear()
print(l)

del(l)

# l=[exp for item in range(1,11)]

# l=[x**2 for x in range(1,11)]
# print(l)

l=[[1,2,3],[4,5,6],[7,8,9]]
print(l[0][0])

for i in l:
    for j in i:
        print(j,end=' ')
    print(   )    
