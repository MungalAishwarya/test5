Asalary=float(input("Enter Annual salary: "))
Msalary=Asalary/12
print("Msalary:",Msalary)
if(Msalary>=50000):
    tax=Msalary*0.12
    Msalary=Msalary-tax
    print("Tax",tax)
else:
    print("No Tax")

