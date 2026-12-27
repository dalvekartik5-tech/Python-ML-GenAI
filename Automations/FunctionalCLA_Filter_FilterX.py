import sys

def main():
    if(len(sys.argv)==1):
        print("Uanble to proceed")
        print("Use --h for getting help")
        print("Use --u for getting usage of automation script")
        return

    if (len(sys.argv) == 2):
        if (sys.argv[1] == "--h" or sys.argv[1] == "--H"):
            print("For division enter two numbers seprated by space")
            print(f"Example : python {sys.argv[0]} 21 7")
            return
        
        elif (sys.argv[1] == "--u" or sys.argv[1] == "--U"):
            print(f"Usage : python {sys.argv[0]} 21 7")
            print("First argument : Any Integer")
            print("Second argument  : Any Integer")
            return
        
        else:
            print("Inavlid Flag : use either --u or --h")
            return

    if(len(sys.argv)!=3):
        print("Invalid no of argument")
        return
    
    print("-"*41)
    print("----- Marvellous Automation System -----")
    print("-"*41)

    no1=int(sys.argv[1])
    no2=int(sys.argv[2])

    ans=0
    ans=no1/no2 #business logic

    print("Division is  : ",ans)

    print("-"*41)
    print("--------------- Thank You----------------")
    print("-"*41)

if __name__=="__main__":
    main()