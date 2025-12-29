distance=int(input("enter distance in kilometers:"))
if(distance<=10):
    cost=distance*10
    print(cost)
else:
    cost=distance*8
    print(cost)
    print("Total travel cost of",cost)

