def Addition(no1,no2):
    result=None
    result=no1+no2
    return result

def main():
    ans=Addition(10,20)
    print(ans)

    ans=Addition(10.2,30.3)
    print(ans)

    ans=Addition("kd","mk")
    print(ans)

if __name__=="__main__":
    main()