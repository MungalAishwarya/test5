cost=float(input("Enter product cost:"))
quantity=int(input("Enter product quantity:"))
BillAmt=cost*quantity
print("BillAmt",BillAmt)
if(BillAmt>5000):
    discount=BillAmt*0.20
    print("Discount",discount)
    finalBill=BillAmt-discount
    print("Final Bill",finalBill)