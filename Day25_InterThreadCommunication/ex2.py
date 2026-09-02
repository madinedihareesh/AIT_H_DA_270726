from threading import Thread
from time import sleep
from queue import Queue
# class Mydata:
#     def __init__(self):
#         self.data=0
#         self.flag=False
#         self.lock=Lock()

#     def put(self,v):
#         while self.flag!=False:
#             pass
#         self.lock.acquire()
#         self.data=v
#         self.flag=True
#         self.lock.release()
#         sleep(0.5)

#     def get(self):
#         while self.flag!=True:
#             pass
#         self.lock.acquire()
#         x=self.data
#         self.flag=False
#         self.lock.release()
#         sleep(0.5)
#         return x


def producer(d):
    i=1
    while True:
        d.put(i)
        print('Producer :',i)
        sleep(0.5)
        i+=1

def consumer(d):
    while True:
        x=d.get()
        print('consumer',x)
        sleep(0.5)
# data=Mydata()
q=Queue()

t=Thread(target=lambda :producer(q))
t1=Thread(target=lambda :consumer(q))

t.start()
t1.start()
t.join()
t1.join()