# write a py program to read the month number as input for the user and print the respective number of days present in that month?
m =int (input('enter month number'))
if (m==1 or m==3 or m==5 or m==7 or m==8 or m==10 or m==12):
    print('31 days')
elif(m==2):
    print('28 or 29 days')
elif('m==4 or m==6 or m==9 or m==11'):
    print('30days')
else:
    print('invalid month')