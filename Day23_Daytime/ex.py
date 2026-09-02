from datetime import time,date,datetime,timedelta

'''print(time(12,12,12,1987))
print(date(2026,8,31))
# print(date(2019,2,29))
print(datetime(2026,8,31,11,19,45,1987))
print(datetime.now())
print(datetime.today())

today=date.today()
print(today)
print(today.year)
print(today.month)
print(today.day)


t=time(12,12,12)
print(t.hour)
print(t.minute)
print(t.second)

n=datetime.now()
print(n.year)
print(n.month)
print(n.second)
print(n.day)
print(n.hour)
print(n.minute)

now=datetime.now()
print(now)
formateddate=now.strftime('%d %B %y %I %M %S %p')
print(type(formateddate))

date_str="31-08-2026"
de=datetime.strptime(date_str,"%d-%m-%Y")
print(type(de))

today_date=datetime.today()
print(today_date)
af_6months=today_date+timedelta(days=180)
print(af_6months)


# d1=datetime(1994,4,18,18,23,12)
# d2=datetime.today()
# print(d2-d1)

d=datetime(2026,8,30)
print(d.weekday())'''

d1=int(input('Enter the year : '))
d2=datetime.today().year

print(d2-d1)