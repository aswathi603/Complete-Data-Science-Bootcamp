## Multithreading
## When to use Multi Threading 

### 1. I/O bound Task: Tasks that spend more time waiting for I/Ooperations
### e.g-> (file operations,network requests.)

### 2. Concurrent Exceution: When you want to immprove the throughput of your application by performing multiple operations concurrently.


import threading
import time

def print_number():
    for i in range(5):
        time.sleep(2)
        print(f"Numbers: {i}")

def print_letter():
    for letter in "abcde":
        time.sleep(2)
        print(f"Letter:{letter}")


##crete 2 threads
t1=threading.Thread(target=print_number)
t2=threading.Thread(target=print_letter)

started_time=time.time()
## Start the thread 
t1.start()
t2.start()

## wait for the thread to complete
t1.join()
t2.join()

finished_time=time.time()-started_time
print(finished_time)

