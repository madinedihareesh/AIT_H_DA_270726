'''
while (centinal loop)
for (for each)
'''   


'''i=1
while i<11:
    print(i)
    i+=1'''

'''i=10
while i>0:
    print(i)
    i-=1'''


'''num=int(input('Enter a number: '))
i=1
while i<11:
    print(num,'*',i,'= ',num*i)
    i+=1'''

'''
num=1234
sum=0
while num>0:
    res=num%10
    sum+=res
    num//=10

print(sum) '''   


'''num=1234
duo=num
out=0
while num>0:
    res=num%10
    out=out*10+res
    num//=10
if duo==out:
    print('palendrome')
else:
    print('not a palndrome') '''      

'''
*
* *
* * *
* * * *
* * * * *
'''

'''i=1
while i<6:
    j=1
    while j<6:
        if j>=i:
            print('*',end=' ')
        j+=1
    print()    
    i+=1    

i=1
while i<6:
    j=1
    while j<6:
        if i>=j:
            print('*',end=' ')
        j+=1
    print()    
    i+=1   '''     

'''string='* '
i=1
while i<6:
    print(string*i)
    i+=1'''


'''
- - - - *
- - - *  *
- - *  *  *
'''

'''i=1
while i<6:
    print(' '*(5-i)+'* '*i)
    i+=1'''

'''
A
B C
D E F
G H I J 
K L M N O
'''
'''c=1
i=1
while i<6:
    j=1
    while j<=i:
        print(c,end=' ')
        c+=1
        j+=1
    print()
    i+=1   ''' 

'''
for i in seq:

i=0
while i<len(string):
    print(string[i])
    i+=1
'''
'''string='ABCDEF'
l=[1,2,3,4,5]
t=(1,2,3,4,5)
for i in string:
    print(i)

for i in l:
    print(i)

for i in t:
    print(i)'''


'''print(list(range(10)))
print(list(range(1,10)))
print(list(range(1,10,2)))'''

# for i  in range(1,11):
#     print(i)

upto=11
i=1
while i<upto:
    if i%2==0:
        print(i,'is an even number')
    else:
        print(i,'odd number')  
    i+=1      

for i in range(1,11):
    if i %2==0:
        print(i,'even number')
    else:
        print('odd numnber')        