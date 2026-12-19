print("========================================================================")
print("=======================  Welcome to My ATM  ============================")
print("Please enter your password and verification code to access your account.")
print("========================================================================")
def phone_number_verification(phone_number):
    corect_phone_number = "1234567890"
    if phone_number == corect_phone_number:
        print("Phone number verification successful.\n")
        return True
    else:
        print("Phone number verification failed.\n")
        return False
def verify_credentials(password, verification_code):
    
    correct_password = 1234
    correct_verification_code = 5678

    if password == correct_password and verification_code == correct_verification_code:
        print("Security Verification Accepted.\n")
        return True
    elif password == correct_password and verification_code != correct_verification_code:
        print("Incorrect password and verification code.")
        breakpoint
    elif password != correct_password and verification_code == correct_verification_code:
        print("Incorrect password and verification code.")
        breakpoint
    else:
        print("Security Verification Failed.\n")
        return False
        breakpoint
phone_number = input("Enter your phone number for verification: ")
verified_phone = phone_number_verification(phone_number)
if verified_phone:
    print("Phone number verification successful.\n")
    password = int(input("Enter your password: "))
    verification_code = int(input("Enter your verification code: "))
else:
    print("Phone number verification failed. Exiting the program.")
    exit()

verified = verify_credentials(password, verification_code)

if verified_phone and verified:
    print("Access Granted. Welcome to your account.")
    choice = input("Do you want to withdraw or deposit? (Enter 'w' for withdraw or 'd' for deposit): ").lower()


    if choice == 'w':
                    

            bill100 = 50
            bill50 = 20
            bill20 = 300
            bill10 = 0
            bill5 = 200
            bill1 = 10


            def withdraw(amount, bill100, bill50, bill20, bill10, bill5, bill1):

                out100 = min(amount // 100, bill100)
                amount = amount - out100 * 100
                bill100 = bill100 - out100

                out50 = min(amount // 50, bill50)
                amount = amount - out50 * 50
                bill50 = bill50 - out50

                out20 = min(amount // 20, bill20)
                amount = amount - out20 * 20
                bill20 = bill20 - out20

                out10 = min(amount // 10, bill10)
                amount = amount - out10 * 10
                bill10 = bill10 - out10

                out5 = min(amount // 5, bill5)
                amount = amount - out5 * 5
                bill5 = bill5 - out5

                out1 = min(amount // 1, bill1)
                amount = amount - out1 * 1
                bill1 = bill1 - out1

                print("$100 =", out100)
                print("$50 =", out50)
                print("$20 =", out20)
                print("$10 =", out10)
                print("$5 =", out5)
                print("$1 =", out1)

                if amount == 0:
                    print("Withdrawal successful!")
                    
                else:
                    print("Cannot withdraw remaining $", amount)

                return bill100, bill50, bill20, bill10, bill5, bill1


            while True:

                total_money = ( bill100 * 100 + bill50 * 50 + bill20 * 20 + bill10 * 10 + bill5 * 5 + bill1 )

                # print("\nTotal money in ATM: $", total_money)

                amount = int(input("Input withdrawal amount: (0 to exit) "))

                if amount == 0:
                    print("Thank you for using the ATM.")
                    break

                if amount > total_money:
                    print("Not enough money in ATM.")
                else:
                    bill100, bill50, bill20, bill10, bill5, bill1 = withdraw( amount, bill100, bill50, bill20, bill10,bill5, bill1 )
                    break
    elif choice == 'd':
        amount = float(input("Enter the amount to deposit: "))
        print(f"You have deposited ${amount:.2f}.")
        if amount > 10000:
            print("Note: Deposits over $10,000 may require additional verification.")