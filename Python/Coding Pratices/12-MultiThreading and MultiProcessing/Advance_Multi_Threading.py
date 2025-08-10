## MultiThreading With  Thread Pool Executor

from concurrent.futures import ThreadPoolExecutor
import time

def print_number(num):
    time.sleep(1)
    return f"Number {num} : {num}"

num=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]

with ThreadPoolExecutor(max_workers=3) as executor:
    results=executor.map(print_number,num)

for res in results:
    print(res)













