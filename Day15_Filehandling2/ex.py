# '''file=open('sample.txt','w')
# file.write('''Hi there!
# Hello world
# ''')
# file.close()'''


# file=open('sample.txt','a')
# file.write('''How are you?
# i am doing fine
# how about you?
# i am doing Grate''')
# file.close()


# with open('sample.txt','r') as f:
#     data=f.read()
#     print(data)

# print('retriving of data is completed')


# with open('sample.txt','w+') as f:
#     f.write('''HI there!
#     hello python''')
#     f.seek(0)
#     print(f.tell())
#     data=f.read()
#     print(data)


# with open('sample.txt','r+') as f:
#     data=f.read()
#     value=len(data)
#     f.seek(value)
#     f.write('\nHello world')


# with open('sample.txt','a+') as f:
#     f.write('\nHow are you doing')
#     f.seek(0)
#     data=f.read()
#     print(data)

data=None
with open('python.png','rb') as f:
    data=f.read()
    


with open('pythonclone.png','wb') as f:
    f.write(data)    