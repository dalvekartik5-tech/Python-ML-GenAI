from  functools import reduce
def CheckEven(no):
    return (no%2 == 0)

def increment(no):
    return no+1

def Addition(a,b):
    return a+b

def main():
    Data=[1,2,3,4,5,6]

    print("Input Data : ",Data)

    FData = list(filter(CheckEven,Data))
    print("Data after Filter : ",FData)

    MData=list(map(increment,FData))
    print("Data after mapping  : ",MData)

    RData=reduce(Addition,MData)
    print("Data after reducing  : ",RData)
    

if __name__=="__main__":
    main()