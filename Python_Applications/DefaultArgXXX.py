def AreaOfCircle(raidus=10.5,PI=3.14):       #ERROR
    result=None
    result=PI*radius*radius
    return result

def main():
    ans=AreaOfCircle()
    print(ans)

    ans=AreaOfCircle(20.5,7.5)
    print(ans)

    ans=AreaOfCircle(PI=7.5,radius=10.5)
    print(ans)
if __name__=="__main__":
    main()