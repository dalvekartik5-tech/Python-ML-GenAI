def summesion(Values):
    total = 0
    for x in Values:
        total = total + x
    print("Summation is :", total)

def main():
    Data = []
    no = int(input("Enter number of elements : "))
    print("Enter your elements : ")
    for i in range(no):
        val = int(input())
        Data.append(val)
    summesion(Data)

if __name__ == "__main__":
    main()
