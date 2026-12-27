def addition(no1,no2):
    result=0
    result=no1+no2
    return result

def main():
    value1=int(input("Enter first number : "))
    value2=int(input("Enter second number : "))

    Sum=addition(value1,value2)   
    
    print("Addition is : ",Sum)


if __name__ == "__main__":
    main()