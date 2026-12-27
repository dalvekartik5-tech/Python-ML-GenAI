#Parallel processing

import threading

def Add(A,B):
    ans=A+B
    print("Addition is  : ",ans)

def Sub(A,B):
    ans=A-B
    print("Substraction is  : ",ans)

def main():
    print("Main thread started")

    t1=threading.Thread(target=Add,args=(11,10,))
    t2=threading.Thread(target=Sub,args=(11,10,))

    t1.start()
    t1.start()

    print("Main thread teminated")

if __name__=="__main__":
    main()
