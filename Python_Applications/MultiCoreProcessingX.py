import multiprocessing
import os

def sumcube(no):
    sum = 0
    print("PID is  : ",os.getpid())
    for i in range(1 , no+1):
        sum = sum + (i**3)

    return sum
    
def main():
    print("PID if main process is  : ",os.getpid())
    
    Data = [10000000 , 20000000 , 30000000 ,40000000]
    result = []
  

    pobj = multiprocessing.Pool()

    result = pobj.map(sumcube , Data)
    
    pobj.close()
    pobj.join()

    print(result)

if __name__ == "__main__":
    main()

