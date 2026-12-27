
def main():
    Data = []
    no=int(input("Enter number of elements  : "))

    print("Enter your elements : ")
    
    for i in range(no):
        no=int(input())
        Data.append(no)
    
    print("User Entered Data : ",Data)
    
if __name__=="__main__":
    main()