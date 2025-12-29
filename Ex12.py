cost=float(input("Enter the cost of product: "))
quantity=float(input("Enter the quantity of product: "))
card=input("Enter the card name: ")
billAmt=cost*quantity
d=15
finalBill = billAmt - d
if(card=="ICICI"):
    d=15*billAmt
    print("BillAmt", billAmt)
    print("Discount", d)
    print("Final Bill", finalBill)
else:
    d=0

