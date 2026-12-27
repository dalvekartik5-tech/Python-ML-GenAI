import time
import multiprocessing


def sumeven(no):
    sum=0
    print("Sum Even thread started")
    for i in range(2,no,2):
        sum=sum+i

    print("Sum of even elements : ",sum)

def sumodd(no):
    sum=0
    print("Sum Odd thread started")
    for i in range(1,no,2):
        sum=sum+i

    print("Sum of odd elements are  : ",sum)    

def main():
    print("Main Thread started")
   

    t1=multiprocessing.Process(target=sumeven,args=(90000000,))
    t2=multiprocessing.Process(target=sumodd,args=(900000000,))

    t1.start()
    t2.start()
    
    t1.join()
    t2.join()

start_time=time.perf_counter()
end_time=time.perf_counter()
print(f"TIme Required : {end_time-start_time:.4f}")
    
print("Main Thread Terminated")

if __name__=="__main__":
    main()