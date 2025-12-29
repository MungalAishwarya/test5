units=int(input('enter no.of units consumed:'))
if(units<=100):
    bill=units*1.5
elif(units<=200):
    bill=units*2.5
elif(units<=300):
    bill=units*4
else:
    bill=units*6
    print('Total electricity bill:',bill)