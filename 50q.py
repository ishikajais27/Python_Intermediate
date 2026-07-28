import threading
import time


def a():
    print("Downloading File A...")
    time.sleep(3)
    print("File A Downloaded")


def b():
    print("Downloading File B...")
    time.sleep(2)
    print("File B Downloaded")


x = threading.Thread(target=a)
y = threading.Thread(target=b)

x.start()
y.start()

x.join()
y.join()

print("Both Downloads Completed")