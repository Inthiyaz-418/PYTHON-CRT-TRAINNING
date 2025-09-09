balance=int(input("Enter the balance :"))
if(balance==0):
    print("RECHARGE REQUIRED")
elif(balance<=100):
    print("LOW DATA WARNING")
else:
    print("SUFFICIENT DATA AVAILABLE")