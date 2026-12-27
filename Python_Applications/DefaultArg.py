def AreaOfCircle(radius,PI):
    result=None
    result=PI*radius*radius
    return result

def main():
    ans=AreaOfCircle(10.5,3.14)
    print(ans)

    ans=AreaOfCircle(PI=3.14,radius=10.5)
    print(ans)

if __name__=="__main__":
    main()