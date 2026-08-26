from random import randint,choices
import string


'''rannum=randint(1,20)
scoure=20

while scoure>0:
    gussnum=int(input('Enter your gussumber: '))
    if rannum==gussnum:
        print(f'you gussed correct an your scour is {scoure}')
        break
    else:
        if gussnum>rannum:
            print('The gussnum is too high')
            scoure-=4
        else:
            print('the gussnum i stoo low')   
            scoure-=4
else:
    print('you lost the game')  '''     


s=string.ascii_letters
s1=string.digits
print(s1)
print(s)
ranstr=choices(s,k=4)
print(ranstr)