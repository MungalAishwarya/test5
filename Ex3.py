balance=6000
withdrawAmt=float(input("enter withdraw amount:"))
update_balance=balance-withdrawAmt
if(withdrawAmt<=balance):
    print("update_balance:",update_balance)
else:
    print("sorry..! you have low funds")


