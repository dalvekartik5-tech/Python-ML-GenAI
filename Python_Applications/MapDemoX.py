CheckEven =lambda no :  (no%2 == 0)

increment = lambda no :  (no+1)


def main():
    Data=[1,2,3,4,5,6]

    print("Input Data : ",Data)

    FData = list(filter(CheckEven,Data))
    print("Data after Filter :  ",FData)

    MData=list(map(increment,FData))
    print("Data after mapping  : ",MData)
    

if __name__=="__main__":
    main()