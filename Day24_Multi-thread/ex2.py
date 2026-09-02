from threading import Thread,Lock,Semaphore

l=Semaphore(2)
class MyThread(Thread):
    def __init__(self, f, *args, **kwargs):
        # Correctly initialize the base Thread class
        super().__init__(*args, **kwargs)
        # Store the custom variable locally
        self.f = f

    def run(self):
        # Safely loop through and print elements
        l.acquire()
        for i in self.f:
            print(i)
        l.release()    

# Instantiate with the string as the first custom argument
t = MyThread('0123456789')
t1=MyThread('abcdefghij')   
t2=MyThread('ABCDEFGHIJ')
t.start()
t1.start()
t2.start()
t.join()
t1.join()
t2.join()
