age = int(input("Enter your age : "))

if( ( age >=0 ) & ( age <= 10 ) ):
    print("Free Entry")
elif( ( age >= 11 ) & ( age <= 40 ) ):
    print("Ticket price : 1000/-")
elif( ( age >= 41 ) and ( age <= 65 ) ):
    print("Ticket price : 700/-")
else:
    print("Ticket price : 500/-")