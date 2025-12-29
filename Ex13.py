from conditional_statement.Ex10 import quantity

Tcost=int(input("Enter ticket cost: "))
quantity=int(input("Enter quantity of ticket: "))
BillAmt=Tcost*quantity
code=input("Enter cupon code: ")
if(code=="SAVE20"):
    discount=code*20
    print("Discount",discount)