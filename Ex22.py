age=int(input("Enter your age: "))
qualification=input("Enter your qualification: ")
experience=int(input("Enter your experience: "))
if(age>=18):
    print("Eligible")
    if(qualification=="graduate"):
      print("Graduate")
      if(experience>=2):
        print("Prefferred")
else:
    print("Not Eligible")

