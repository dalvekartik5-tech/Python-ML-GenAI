print("Marvellous")

print("Demonstration of exception handling")

no1=int(input("Enter your first number : "))

no2=int(input("Enter your first number : "))

try:
    ans=no1/no2
    print("Division is  : ",ans)

except ZeroDivisionError:
    print("Unable to divide by zero")

finally:
    print("Inside finnaly block to realse all resources")

print("End of exception handling applicatipon")