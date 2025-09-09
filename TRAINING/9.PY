# program to read integer values as input form user find middle number
num1=int(input('Enter the first number :'))
num2=int(input('Enter the second number :'))
num3=int(input('Enter the third number : '))
if (num1<num2 and num1>num3):
   print(f" num1 is middle number")
elif (num2>num1 and num2<num3):
   print(f"num2 is middle number")
else:
    print("num3 is middle number")