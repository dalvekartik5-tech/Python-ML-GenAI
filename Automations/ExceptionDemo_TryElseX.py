def main():
    ans=0
    try:
        no1=int(input("Enter your first number  : "))
        no2=int(input("Enter your second number  : "))

        ans=0

        ans=no1/no2 #business logic

    except ZeroDivisionError:
        print("Unable to Divide by 0")
        return

    except ValueError:
        print("Unable to divide by letter")
        return

    else:
        print("Division is  : ",ans)

    finally:
        print("Inside Finally Block")
        

if __name__=="__main__":
    main()