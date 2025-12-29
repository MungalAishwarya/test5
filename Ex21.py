Temp=float(input("Enter the Temperature: "))
cough=input("do you have cough? (yes/no).")
tiredness=input("do you have tiredness? (yes/no).")
if(Temp>99):
    print("You have Fever.")
if(cough=="yes"):
    print("You might have a cold.")
if(tiredness=="yes"):
    print("Take Some Rest.")
