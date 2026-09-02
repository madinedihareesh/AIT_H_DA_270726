import os
import datetime

print(os.getcwd())
# os.mkdir('Day23_DatetimeModule')
# os.rmdir('Day23_DatetimeMOdule')
# os.makedirs('Grad\\parent\\child')
# os.removedirs('Grad\\parent\\child')
# with open('sample.txt','w') as f:
#     f.write('''Hello world\nHow are you doing\ni am doing fine\nhow about you''')
# os.rename('sample.txt','greeting.txt')
# os.remove('greeting.txt')
# res=os.path.exists('\\Users\\APPLE\\Desktop\\session\\AIT_H_DA_270726\\sample.txt')
# print(res)

# path='\\Users\\APPLE\\Desktop\\session\\AIT_H_DA_270726\\sample.txt'

# print(os.path.basename(path))
# print(os.path.dirname(path))
# print(os.path.split(path))
# print(os.path.join('\\Users\\APPLE\\Desktop\\session\\AIT_H_DA_270726','sample.txt'))

os.chdir('.\\Prac')
print(os.getcwd())
info=os.stat('ex.py')
atime=info.st_atime
mtime=info.st_mtime
print(datetime.datetime.fromtimestamp(atime).ctime())
print(datetime.datetime.fromtimestamp(mtime).ctime())
