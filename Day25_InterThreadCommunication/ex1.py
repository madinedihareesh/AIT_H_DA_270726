from threading import Thread,Lock,Condition
from time import sleep
class Mydata:
    def __init__(self):
        self.data=0
        # self.flag=False
        # self.lock=Lock()
        self.cv=Condition()

    def put(self,v):
        self.cv.acquire()
        self.cv.wait(timeout=0)
        self.data=v
        
        self.cv.notify()
        self.cv.release()
        sleep(0.5)

    def get(self):
        self.cv.acquire()
        self.cv.wait(timeout=0)
        x=self.data
        
        self.cv.notify()
        self.cv.release()
        sleep(0.5)
        return x

def producer(d):
    i=1
    while True:
        d.put(i)
        print('Producer :',i)
        i+=1

def consumer(d):
    while True:
        x=d.get()
        print('consumer',x)
data=Mydata()

t=Thread(target=lambda :producer(data))
t1=Thread(target=lambda :consumer(data))

t.start()
t1.start()
t.join()
t1.join()