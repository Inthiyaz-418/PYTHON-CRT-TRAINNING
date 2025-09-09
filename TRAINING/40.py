temp=int(input("Enter the temp :"))
if(temp<0):
    print("Freezing Weather")
elif(temp>=0 and temp<=20):
    print("cold weather")
elif(temp>=21 and temp<35):
    print("Normal weather")
else:
    print("Hot weather")