def AreaOfCircle(PI=3.14,radius):       #ERROR
    result=None
    result=PI*radius*radius
    return result

def main():
    ans=AreaOfCircle(10.5)
    print(ans)

    ans=AreaOfCircle(10.5,7.5)
    print(ans)

    ans=AreaOfCircle(PI=7.5,radius=10.5)
    print(ans)
if __name__=="__main__":
    main()