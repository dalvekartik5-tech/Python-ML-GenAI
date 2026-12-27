def summesion(Values):
    sum=0
        
    for x in Values:
        sum=sum+x

    print("Summesion is  : ",sum)

def main():
    Data = []
    no=int(input("Enter number of elements  : "))

    print("Enter your elements : ")
    
    for i in range(no):
        no=int(input())
        Data.append(no) 

    summesion(Data)


if __name__=="__main__":
    main()