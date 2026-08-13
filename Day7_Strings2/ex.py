'''
Finding and Indexing
'''
String='AchieverseIT'
'''
find
rfind
index
rindex
'''

'''print(String.find('e',String.find('e')+1))
print(String.rfind('e'))
print(String.find('b'))'''

'''print(String.index('e'))
print(String.rindex('e'))
# print(String.index('b'))'''


'''
formating methods
ljust
rjust
center
zfill
strip
lstrip
rstrip
'''
'''print(String.ljust(len(String)+4,'$'))
print(String.rjust(len(String)+4,'$'))
print(String.center(len(String)+4,'$'))
print(String.zfill(len(String)+4))
S1='    JAMES    '
print(len(S1))
print(len(S1.lstrip()))
print(len(S1.rstrip()))
print(len(S1.strip()))
print(String.count('e'))'''

'''
Joins & Splits
'''
# s1='/'
# s2='abc'
# print(s1.join(s2))

# print(String.replace('IT','Information Technology'))
'''s='Hello@world'
print(s.split('@'))'''

para='''Hi there!
how are you doing
i am doing fine
what are you doing
i am currently learning python
'''
print(para.splitlines())

'''
prefix Sufix
startswith
endswith
removeprefix
removesufix
partion
rpartion
'''
# students=['A.ameen','A.bala','B.surendhra','B.pavan']
# for i in students:
#     if i.startswith('A'):
#         print(i)

'''s='onpython'
print(s.removeprefix('py'))
print(s.removesuffix('on'))

email='hareesh@achieversit.com'
print(email.partition('@'))'''

'''
Uppercase Lowercase
'''
'''movie='back to the feature'
m1='I Robot'
print(movie.upper())
print(movie.lower())
print(movie.title())
print(m1.casefold())
print(m1.swapcase())'''


# Enquiry
# d='123'
# print(d.isalpha())

'''
String formatting types:
c-style
.format
f''
'''
d='SSD'
p=120.79
s=500

'''
c-style
%s string
%f float
%F
%g
%d
'''
'''
print('i am planning to buy a %s with %d GB costs around %f'%(d,s,p))
print('i am planning to buy a {0} with {2} GB costs around $ {1}'.format(d,p,s))
print(f'i am planning to buy a {d} with {s} GB and costs arounf {p}')
'''


