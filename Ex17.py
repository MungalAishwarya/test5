pin=int(input("enter your pinnumber: "))
balance=5000
if(pin==1122):
    print("withdraw amount:")
    withdrawAmt=float(input("enter withdraw amount: "))
    update_balance=balance-withdrawAmt
    print("update_balance:",update_balance)
else:
    print("please check your pinnumber")