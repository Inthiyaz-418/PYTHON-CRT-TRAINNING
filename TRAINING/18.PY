amount=int(input("enter the amount :"))
if (amount<=5000 and amount%100==0):
    print("allow withdrawal")
else:
    print("insufficient balance or amount not % 100")