import random as r

print(r.random()) ## 0 to 1
num=r.randint(1,10)
print(num)

num1=r.randint(1,10)
print(num1)

num3=r.randrange(1,30,2)
print(num3)

l=['red','green','orange','yellow','black','blue']
print(r.choice(l))

print(r.choices(l,k=3))

res=r.sample(l,k=2)
print(res)
r.shuffle(l)

print(l)