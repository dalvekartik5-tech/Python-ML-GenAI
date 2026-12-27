import airthmatic

def main():
    value1=int(input("Enter first number : "))
    value2=int(input("Enter second number : "))

    Sum=airthmatic.addition(value1,value2)
    Sub=airthmatic.substraction(value1,value2)   
    
    print("Addition is : ",Sum)
    print("Substraction is : ",Sub)


if __name__ == "__main__":
    main()