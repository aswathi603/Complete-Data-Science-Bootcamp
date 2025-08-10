### Multi Processing 
##It allows the processes that run in parallel 
##When to use the multiprocessing 
### 1.CPU Bound Tasks:Tasks that are heavy on CPU usage.(mathematical computation ,data processing)
### 2.Parallel Execution -Multiple cores of the CPU

import multiprocessing
import time

def  squared_numbers():
    for i in range(5):
        time.sleep(1)
        print(f"Square of {i} is: {i*i}")

def  cubed_numbers():
    for i in range(5):
        time.sleep(1.5)
        print(f"Cube of {i} is: {i*i*i}")

if __name__=="__main__":

    ##Create 2 Processes
    p1=multiprocessing.Process(target=squared_numbers)
    p2=multiprocessing.Process(target=cubed_numbers)


    started_time=time.time()

    ### Start the process
    p1.start()
    p2.start()

    ##Wait for the processes to complete 
    p1.join()
    p2.join()

    finished_time=time.time()-started_time
    print(finished_time)


