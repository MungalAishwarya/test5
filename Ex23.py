income=float(input("Enter Your Income: "))
if(income>25000):
 credit_s=int(input("Enter Your Credit Score: "))
 if(credit_s>700):
  print('Eligible')
 else:
  print("Improve Your Credit Score.")
else:
    print("Income is low for loan.")
