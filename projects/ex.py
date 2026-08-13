customers=[]
d={}
name=input('Enter the name of customer: ')
username=input('Enter username: ')
password=input('Enter password: ')
Balance=int(input('Enter your opaning balance: '))

d['name']=name
d['username']=username
d['password']=password
d['Balance']=Balance

customers.append(d)

print(customers[0]['username'])