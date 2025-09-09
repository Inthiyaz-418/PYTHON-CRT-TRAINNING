# wrt a py program to print multiplication table of n
n=int(input('Enter the integer value :'))
print("MUltiplication Table of {n} :")
for i in range(1,11):
  print(f"{n} * {i} = {n*i}")