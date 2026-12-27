import sys

def main():
    if(len(sys.argv)!=3):
        print("Invalid no of argument")
        return
    
    no1=int(sys.argv[1])
    no2=int(sys.argv[2])

    ans=0
    ans=no1/no2 #business logic

    print("Division is  : ",ans)

if __name__=="__main__":
    main()