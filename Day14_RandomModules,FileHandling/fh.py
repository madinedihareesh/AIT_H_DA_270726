'''
modes:
r read
w write
a append

r+
w+
a+

rb
wb

seek()
tell()
'''

# file=open('sample.txt','w')
# print(file.writable())
# file.write('''HI there!
# Ho w are?
# are you doing fine
# i am doing grate
# it's good to have you hear.''')
# file.close()

file=open('sample.txt','w')
file.write('''HI there!
How are you doing
i am doing grate''')
print(file.tell())
file.close()


file=open('sample.txt','r')
print(file.tell())
file.seek(3)
txt=file.read()
print(txt)
file.close()
