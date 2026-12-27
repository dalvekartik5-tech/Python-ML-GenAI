import sys

def main():
    no1=int(sys.argv[1])
    no2=int(sys.argv[2])

    ans=0
    ans=no1/no2 #business logic

    print("Division is  : ",ans)

if __name__=="__main__":
    main()