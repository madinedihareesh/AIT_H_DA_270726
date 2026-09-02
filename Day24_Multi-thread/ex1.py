from threading import Thread,Lock,Semaphore
from time import sleep

l=Semaphore(2)
def str_reader(f):
    l.acquire()
    for i in f:
        print(i)
        sleep(0.5)
    l.release()    

t=Thread(target=str_reader,name='number',args=('01234',))
t1=Thread(target=str_reader,name='alpha',args=['abcdefghij'])
t2=Thread(target=str_reader,name='upper',args=['ABCDEFGHIJ'])

t.start()
t1.start()
t2.start()
t.join()
t1.join()
t2.join()
