'''
1.Sing up
2.Sing in
3.Home page
'''

Name=input('Enter your name: ')
username=input('Enter your Username: ')
password=input('Enter your password: ')
Confirm_password=input('Enter your password again: ')
if password==Confirm_password:
    print('''Registration Successfull''')
else:
    print('''The cpassword is not matching with password''')
Balance=int(input('Enter you Inital Diposite:'))
print('''****Welcome to Python Bank****
''')        
uname=input('Enter your username: ')
pword=input('Enter your password: ')
if username==uname and Confirm_password==pword:
    while True:
        print('''****Please select your choice 
                    1. Dipostie
                    2. Withdraw
                    3. Bal Enquiry
                    4. Logout
                    ****''')
        choice=int(input('Enter your choice'))
        match choice:
            case 1:
                damount=int(input('Enter the amount to Diposite'))
                if damount>0:
                    Balance+=damount
                    print(damount,'is diposited successfull')
                else:
                    print('Please enter valid amount')
            case 2:
                wamount=int(input('Enter your withdrawl amount: '))
                if wamount>0:
                    if wamount<Balance:
                        Balance-=wamount
                        print(wamount,'withdrawl successfull')
                    else:
                        print('Insuffient Funds')
                else:
                    print('Enter valid amount')
            case 3:
                print('your account current balance is: ',Balance) 
            case 4:
                print('**** Thank you for visiting Python Bank ****')
                break                                   

else:
    print('Please enter calid cradencitals')    