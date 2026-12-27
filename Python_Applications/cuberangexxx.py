import os

def sumcube(no):
    sum = 0

    print("PID is  : ",os.getpid())
    for i in range(1 , no+1):
        sum = sum + (i**3)

    return sum
    
def main():
    
    
    Data = [10000000 , 20000000 , 30000000 ,40000000]
    result = []

    for no in Data:
        ret = sumcube(no)
        result.append(ret)

    print(result)


