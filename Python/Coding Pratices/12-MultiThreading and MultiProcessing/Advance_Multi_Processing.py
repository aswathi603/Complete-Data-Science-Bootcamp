## MultiProcessing with ProcessPollExecutor

from concurrent.futures import ProcessPoolExecutor
import time

def  squared_numbers(num):
    time.sleep(1)
    return f"Square of {num} is: {num*num}"

num=[1,2,3,4,5,6,7,8,9]
if __name__=="__main__":
    with ProcessPoolExecutor(max_workers=4) as executor:
        result=executor.map(squared_numbers,num)

    for res in result:
        print(res)


