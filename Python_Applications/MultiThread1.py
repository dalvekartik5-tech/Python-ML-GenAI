#Serial processing


def Add(A,B):
    ans=A+B
    print("Addition is  : ",ans)

def Sub(A,B):
    ans=A-B
    print("Substraction is  : ",ans)

def main():
    print("Main thread started")

    Add(11,10)
    Sub(11,10)

    print("Main thread teminated")



if __name__=="__main__":
    main()

