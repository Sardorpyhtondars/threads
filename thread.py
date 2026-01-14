import threading
import random
import time
#
# def random_num():
#     return random.randint(1, 100)
#
# thread1 = threading.Thread(target=random_num)
# thread1.start()
# thread1.join()

# a=1000
# b=1
# i=0
# def sum(a,b):
#     while i<1000:
#         i+=1
#         c=a+b
#
# thread1=threading.Thread(target=sum,args=(a,b))
# thread1.start()
#
# def substract(a,b):
#     while i<1000:
#         i+=1
#         c=a-b
# thread2=threading.Thread(target=substract,args=(a,b))
# thread2.start()

# def random_num():
#     time.sleep(2)
#     print(random.randint(1, 100))
#
# threads =[]
#
# for i in range(5):
#     t=threading.Thread(target=random_num)
#     t.start()
#     threads.append(t)
#
# for t in threads:
#     t.join()

# Homework
# 1.
# def random_num():
#     time.sleep(1)
#     thread_=threading.current_thread().name
#     print(thread_)
#
# thread1=threading.Thread(target=random_num)
# thread1.start()

# 2.
# def random_num():
#     start = time.time()
#     thread_=threading.current_thread()
#     print(thread_, start)
#
# threads=[]
# for i in range(4):
#     t=threading.Thread(target=random_num)
#     threads.append(t)
#     t.start()

# 3.
# def random_num():
#     sleep_time = random.randint(1, 3)
#     time.sleep(sleep_time)
#     thread_=threading.current_thread().name
#     print(thread_, sleep_time)
#
# threads=[]
# for i in range(5):
#     t=threading.Thread(target=random_num)
#     threads.append(t)
#     t.start()

# 4.
# result=[]
# def square():
#     number=random.randint(1,10)
#     square_=number*number
#     result.append(square_)
#     print(square_)
#
# print(result)
#
# thread1=threading.Thread(target=square)
# thread2=threading.Thread(target=square)
# thread3=threading.Thread(target=square)
# thread4=threading.Thread(target=square)
# thread5=threading.Thread(target=square)
# thread1.start()
# thread2.start()
# thread3.start()
# thread4.start()
# thread5.start()


# 5.
# def random_num():
#     for i in range(5):
#         thread_=threading.current_thread()
#         print(thread_, ",", i)
#         time.sleep(1)
#
# thread1 = threading.Thread(target=random_num)
# thread2 = threading.Thread(target=random_num)
# thread1.start()
# thread2.start()