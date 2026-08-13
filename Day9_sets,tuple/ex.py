'''
s={1,2,3,4,5,6}
sets are mutable unordered collection of hetrogenious elemets,it wont allow duplicates
'''
# s={1,12.34,True,12+9j,'james'}
# print(type(s))
# print(s)

# Ways for creating sets
'''s=set('python')
print(s)
s=set()
print(type(s))
print(s)'''

# oparators on sets
# s={1,2,3,4,5}
# s1={6,7,8,9,10}
# print(s*3)

# Travaersing 
# s={1,2,3,4,5,6}
# for i in s:
#     print(i)

'''s={1,2,3,4,5}
s1={4,5,6,7,8}
print(s&s1) ## intersection
print(s|s1) ## unioun
print(s1^s) ## sematic difference'''

'''s={1,2,3,4,5}
s1={4,5,6,7,8}
su=s.union(s1)
print(su)
si=s.intersection(s1)
print(si)
sd=s.difference(s1)
print(sd)
sc=s.symmetric_difference(s1)
print(sc)'''

s={1,2,3,4,5}
s1={4,5,6,7,8}
# s.intersection_update(s1)
# print(s)
# s|=s1
# print(s)

# s.difference_update(s1)
# print(s)
# s-=s1
# print(s)

# s.symmetric_difference(s1)
# print(s)
# s^=s1

'''s.add(6)
print(s)
s.remove(6)
print(s)
s.pop()
print(s)
s.update([1,6,7,8])
print(s)
s.discard(6)
print(s)
s.clear()
print(s)'''


# s={1,2,3,4,5,6}
# print(sum(s))
# print(min(s))
# print(max(s))