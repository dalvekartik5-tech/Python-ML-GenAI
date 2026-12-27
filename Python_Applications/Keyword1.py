def Display(Name,Marks,Age):
    print("Student name : ",Name)
    print("Student marks : ",Marks)
    print("Student Age   : ",Age)

def main():
    Display(Age=34,Name="kd",Marks=89.90)
    
   # Display(Age=20,Name="mk",90.8)----->not allowed

if __name__=="__main__":
    main()