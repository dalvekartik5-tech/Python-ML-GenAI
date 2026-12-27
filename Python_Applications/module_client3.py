from airthmatic import addition,substraction

def main():
    value1=int(input("Enter first number : "))
    value2=int(input("Enter second number : "))

    Sum=addition(value1,value2)
    Sub=substraction(value1,value2)   
    
    print("Addition is : ",Sum)
    print("Substraction is : ",Sub)


if __name__ == "__main__":
    main()