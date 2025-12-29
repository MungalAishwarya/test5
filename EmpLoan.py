Asalary = float(input('Enter your Annual salary: '))
Msalary=Asalary/12
print("Monthly Salary is:",Msalary)
if(Msalary>25000):
    experience=int(input('Enter your experience: '))
    if(experience>=2):
        print("1.  Education Loan")
        print("2.  Bank Loan")
        print("3.  Personal Loan")

        ch=int(input('Enter your choice: '))
        if(ch>=1 and ch<=3):
            rate_of_interest=14.8
            Ainterest=(rate_of_interest*experience*Asalary)/100
            print("Monthly Interest Rate:",Ainterest)
            Amount=float(input('Enter your Amount: '))
            Duration=int(input('Enter your Duration: '))
            interestAmount=Ainterest*Duration
            finalAmount=Amount+interestAmount
            EMI=finalAmount/Duration
            print("interestAmount:",interestAmount)
            print("finalAmount:",finalAmount)
            print("EMI:",EMI)
    else:
        print("Sorry...Loan Rejected Due to less Experience")
else:
    print("Sorry...Loan Rejected Due to less Salary")



