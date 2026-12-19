print("========================================================================")
print("=======================  Welcome to My ATM  ============================")
print("Please enter your password and verification code to access your account.")
print("========================================================================")

def phone_number_verification(phone_number):
    corect_phone_number = "1234567890"
    if (phone_number == corect_phone_number):
        return True
    else:
        return False

def card_number_verification(card_number):
    correct_card_number = "1234567890123456"
    if (card_number == correct_card_number):
        return True
    else:
        return False

def verify_password(password):
    correct_password = 1234
    if (password == correct_password):
        return True
    else:
        return False

def verify_vcode(verification_code):
    correct_verification_code = 5678
    if verification_code == correct_verification_code:
        return True
    else:
        return False

def withdraw(amount, bill100, bill50, bill20, bill10, bill5, bill1, total_amount):

    remaining_amount = amount
    
    out100 = min(remaining_amount // 100, bill100)
    remaining_amount -= (out100 * 100)
    
    out50 = min(remaining_amount // 50, bill50)
    remaining_amount -= (out50 * 50)
    
    out20 = min(remaining_amount // 20, bill20)
    remaining_amount -= (out20 * 20)
    
    out10 = min(remaining_amount // 10, bill10)
    remaining_amount -= (out10 * 10)
    
    out5 = min(remaining_amount // 5, bill5)
    remaining_amount -= (out5 * 5)
    
    out1 = min(remaining_amount // 1, bill1)
    remaining_amount -= (out1 * 1)

    print("\nHere are your bills: ")
    print("$100 = ", out100)
    print("$50 = ", out50)
    print("$20 = ", out20)
    print("$10 = ", out10)
    print("$5 = ", out5)
    print("$1 = ", out1)

    # Only deduct money and change bill counts if exact change can be given
    if remaining_amount == 0:
        total_amount -= amount
        bill100 -= out100
        bill50 -= out50
        bill20 -= out20
        bill10 -= out10
        bill5 -= out5
        bill1 -= out1
        print("Withdrawal successfully!")
        
    else:
        dispensed_amount = amount - remaining_amount
        
        total_amount -= dispensed_amount
        
        bill100 -= out100
        bill50 -= out50
        bill20 -= out20
        bill10 -= out10
        bill5 -= out5
        bill1 -= out1

        
        print("Insufficient funds inside the ATM, Remaining Amount: $", remaining_amount)
        print(f"Dispensed ${dispensed_amount} instead.")
        
    return bill100, bill50, bill20, bill10, bill5, bill1, total_amount     #Update the bill counts after withdrawal

print("Select your verification method: ")
print("1. Card Number Verification")
print("2. Phone Number Verification")

pick = input("Enter your choice (1 or 2): ")

if pick == '1':
    card_number = input("Enter your card number: ")
    verified_card = card_number_verification(card_number)

    if verified_card:
        print("Card number verification successful.\n")
        password = int(input("Enter your password: "))
    else:
        print("Card number verification failed. Exiting the program.")
        exit()

elif pick == '2':
    phone_number = input("Enter your phone number for verification: ")
    verified_phone = phone_number_verification(phone_number)

    if verified_phone:      #Based on True
        print("Phone number verification successful.\n")
        password = int(input("Enter your password: "))
    else:                   #Based on False
        print("Phone number verification failed. Exiting the program.")
        exit()

else:
    print("Invalid choice. Exiting the program.")
    exit()

verify_pass = verify_password(password)

if verify_pass:
    print("Password verification successful.\n")
    code = int(input("Enter your verification code: "))
else:
    print("Password verification failed. Exiting the program.")
    exit()

verify_code = verify_vcode(code)
if verify_code:
    print("Verification code successful.\n")
    verified = True
else:
    print("Verification code failed. Exiting the program.")
    verified = False
    exit()

if verified:
    print("Access Granted. Welcome to your account.")

    total_amount = 12500
    bill100 = 50
    bill50 = 20
    bill20 = 300
    bill10 = 0
    bill5 = 200
    bill1 = 10

    while True:
        print(f"\nYou have $ {total_amount} in your bank account.")
        choice = input("Do you want to withdraw or deposit? (Enter 'w' for withdraw or 'd' for deposit or 'e' to exit): ").lower()

        if choice == 'w':
            while True:

                total_money = ((bill100 * 100) + (bill50 * 50) + (bill20 * 20) + (bill10 * 10) + (bill5 * 5) + (bill1 * 1))

                # print("\nTotal money in ATM: $", total_money)

                amount = int(input("Input withdrawal amount: (0 to exit withdrawl) "))

                if amount > total_amount:
                    print("Insufficient funds in your account.")
                    break
                else:
                    if amount == 0:
                        break
                    elif amount > total_money:
                        print("Not enough money inside the ATM.")
                    elif amount < 0:
                        print("Invalid amount. Please enter a positive value.")
                    else:
                        bill100, bill50, bill20, bill10, bill5, bill1, total_amount= withdraw( amount, bill100, bill50, bill20, bill10,bill5, bill1, total_amount )        #Update the bill counts after withdrawal and show the bill counts
                        break

        elif choice == 'd':

            amount = int(input("Enter the amount to deposit: "))
            if amount > 0:
                print(f"You have deposited ${amount}.")
                total_amount += amount
                print(f"You have successfully deposited ${amount}!")
            else:
                print("Invalid deposit amount. Please enter a positive value.")

        elif choice == 'e':

            print("Thank you for using the ATM.")
            break

        else:
            print("Invalid choice. Please enter 'w' for withdraw or 'd' for deposit or 'e' to exit.")
