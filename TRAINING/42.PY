age=int(input("Enter the age :"))
if(age<5):
    print("FREE")
elif(5<age<=12):
    print("HALF TICKET")
elif(13<age<=59):
    print("FULL TICKET")
else:
    print("30% SENIOR CITIZEN DISCOUNT")