def summesion(value):
    print("Values from summesion fucntion : ",value)
    

def main():
    Data = []
    size=int(input("Enter number of elements  : "))

    print("Enter your elements : ")
    
    for i in range(size):
        no=int(input())
        Data.append(no)

    summesion(Data)
    

if __name__=="__main__":
    main()