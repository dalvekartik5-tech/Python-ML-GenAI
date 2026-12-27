import time
import threading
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
    start_time=time.perf_counter()
   

    t1=threading.Thread(target=sumeven,args=(900,))
    t2=threading.Thread(target=sumodd,args=(900,))

    t1.start()
    t2.start()


    end_time=time.perf_counter()
    print(f"TIme Required : {end_time-start_time:.4f}")
        
    print("Main Thread Terminated")

if __name__=="__main__":
    main()