import Marvellous_List 

def main():
    Data = []
    no=int(input("Enter number of elements  : "))

    print("Enter your elements : ")
    
    for i in range(no):
        no=int(input())
        Data.append(no) 

    Ans = Marvellous_List.summesion(Data)


if __name__=="__main__":
    main()