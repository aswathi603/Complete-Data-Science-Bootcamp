'''
Real-World Example: MultiProcessing for CPU-bound Tasks
Scenario: Factorial Calculation
Factorial Calculations , especially for a large numbers,
involve significanty computational work.MultiProcessing
can be used to distribute the workload arcoss multiple
CPU cores,improving  performance 
'''
import multiprocessing
import math
import sys
import time

##Increase the maximum number of digits for integer conversion
sys.set_int_max_str_digits(100000)

## function  to compute factorial of a given numbers
def compute_factorial(num):
    print(f'Computing factorial of {num}')
    res=math.factorial(num)
    print(f"Factorial of {num} is {res}")
    return res

if __name__=="__main__":
    num=[500,600,700,800]

    start_time=time.time()

    ##Create a pool of worker processes
    with multiprocessing.Pool() as pool:
        res=pool.map(compute_factorial,num)

    end_time=time.time()

    print(f"Results: {res}")
    print(f"Time taken: {end_time - start_time} seconds")




