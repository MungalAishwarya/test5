print("Welcome To MAA Hotel")
print("1.  Idly-50.0")
print("2.  Dosa-60.0")
print("3.  Vada-120.0")
print("4.  Puri-100.0")
ch=int(input("Enter your choice: "))
if(ch>=1 and ch<=4):
    if(ch==1):
        itemname=('Idly')
        cost=50.0
    elif(ch==2):
        itemname=('Dosa')
        print("1. Plain Dosa -60.0")
        print("2. Onion Dosa -80.0")
        print("3. Masala Dosa -100.0")
        ch=int(input("Enter your choice: "))
        if(ch>=1 and ch<=3):
            if(ch==1):
                itemname=('Plain Dosa')
                cost =60.0
            elif(ch==2):
                itemname=('Onion Dosa')
                cost=80.0
            elif(ch==3):
                itemname=('Masala Dosa')
                cost=100.0
                print("Item Name is:",itemname)
                print("cost:",cost)
    elif(ch==3):
        itemname=('Vada')
        cost=120.0
    elif(ch==4):
        itemname=('Puri')
        cost=100.0
    print('Itemname is :',itemname)
    print('Cost is :',cost)
    qty=int(input("Enter your quantity: "))
    billAmt=qty*cost
    GST=5
    GSTAmt=billAmt*0.05
    TBill=billAmt+GST
    print('Bill Amount is :',billAmt)
    print('GSTAmt is :', GSTAmt)
    print('TBill is :', TBill)
else:
    print("Sorry...!Invalid choice")