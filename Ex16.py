s1=int(input("enter sub-1 marks:"))
s2=int(input("enter sub-2 marks:"))
s3=int(input("enter sub-3 marks:"))

if(s1>=35 and s1>=35 and s3>=35):
    Total=s1+s2+s3
    Avg=Total/3
    print("Pass")
    print('Total Marks',Total)
    print('Total Avg',Avg)
    if(Avg>=70):
        print("Grade :A")
        if(Avg>=60 and Avg<=70):
            print("Grade :B")
            if(Avg>=50 and Avg<=60):
                print("Grade :C")
            else:
                print("Grade :D")
                print("Total:", Total)
                print("Avg:", Avg)
else:
    print("Better Luck Next Time.")
