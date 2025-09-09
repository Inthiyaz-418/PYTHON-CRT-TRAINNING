# wrt a py program to print even numbers from n to 1?
n=int(input('Enter the integer value :'))
print("even numbers from 1 t0 {n} :")
for i in range(n,0,-1):
  if(i%2==0):
    print(i)