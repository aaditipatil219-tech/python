# def add(a,b):
#     print("Addition:",a+b)
# def sub(a,b):
#     print("Subtraction:",a-b)
# add(10,20)
# sub(20,10)



import threading
import time 


def study():
    for i in range(3):
        print("Studying")
        time.sleep(1)
        
def music():
    for i in range(3):
        print("Listening to music")
        time.sleep(1)
        
def download():
    for i in range(3):
        print("Downloading")
        time.sleep(1)
        
t1=threading.Thread(target=study)
t2=threading.Thread(target=music)
t3=threading.Thread(target=download)

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()