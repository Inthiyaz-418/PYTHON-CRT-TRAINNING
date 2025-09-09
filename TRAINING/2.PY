num=int(input('Enter the integer :'))
if(num>=-9 and num<=9):
    print("Digit")
else:
    print("number")
res="Digit" if (num>=-9 and num<=9) else "number"
print(res)