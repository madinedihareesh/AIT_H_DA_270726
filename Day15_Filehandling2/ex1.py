import csv
datalist=[]
with open('data.csv','r') as f:
    data=csv.DictReader(f)
    for i in data:
        datalist.append(i)

filltered_list=[]
for i in datalist:
    d={}
    d.update({i['Order_ID']:i})
    filltered_list.append(d)

print(filltered_list)    