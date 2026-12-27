import multiprocessing
import os

def sumeven():
    print("Sum Even process started with pid : ",os.getpid())
    print("PID of parentof sumeven is  : ",os.getppid())


def sumodd():
    print("Sum Odd process started with pid : ",os.getpid())
    print("PID of parent of sumodd is  : ",os.getppid())

def main():
    print("Main  Process started with PID : ",os.getpid())
    print(" PID of parents process of main process : ",os.getppid())
   

    t1=multiprocessing.Process(target=sumeven)
    t2=multiprocessing.Process(target=sumodd)

    t1.start()
    t2.start()
    
    t1.join()
    t2.join()



    
print("Main Process Terminated")

if __name__=="__main__":
    main()