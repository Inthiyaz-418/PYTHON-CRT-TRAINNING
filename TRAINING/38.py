bmi=int(input("Enter the BMI :"))
if(bmi<18.5):
    print("Under weight")
elif(18.5<=bmi<25):
    print("Normal weight")
elif(25<=bmi<30):
    print("Overweight")
else:
    print("Obese")