# write a py program to read 3 int values as b input from user and find smallest
num1=int(input('Enter the first number :'))
num2=int(input('Enter the second number :'))
num3=int(input('Enter the third number : '))
if (num1<num2 and num1<num3):
   print(f" num1 is smaller number")
elif (num2<num1 and num2<num3):
   print(f"num2 is smaller number")
else:
    print("num3 is smaller number")