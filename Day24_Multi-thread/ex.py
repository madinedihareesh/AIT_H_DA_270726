from threading import Thread

def aplha():
    for i in range(65,91):
        print(chr(i))

t=Thread(target=aplha,name='Alpha')

t.start()
t.join()

for i in range(65,91):
    print(i)

