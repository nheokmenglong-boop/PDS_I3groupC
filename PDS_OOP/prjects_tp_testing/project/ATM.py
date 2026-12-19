# # print("Welcome to AMT.")
# # p = int(input("Enter your password: "))
# # v = int(input("enter your verification code: "))

# # print("Password accepted.") if p == 1234 else print("Incorrect password.")
# # print("Verification code accepted.") if v == 5678 else print("Incorrect verification code.")

# # print("Do you want to withdraw or deposit?")
# # choice = input("Enter 'w' for withdraw or 'd' for deposit: ")
# # if choice == 'w':
# #     amount = float(input("Enter the amount to withdraw: "))
# #     print(f"You have withdrawn ${amount:.2f}.")
# # elif choice == 'd':
# #     amount = float(input("Enter the amount to deposit: "))
# #     print(f"You have deposited ${amount:.2f}.")
# #     if amount > 10000:
# #         print("Note: Deposits over $10,000 may require additional verification.")
























# atm_inventory = {
#     100: 50,   # $100 bills: 50
#     50: 20,    # $50 bills: 20
#     20: 300,   # $20 bills: 300
#     10: 0,     # $10 bills: 0
#     5: 200,    # $5 bills: 200
#     1: 10      # $1 bills: 10
# }


# user_balance = 5000.00  

# print("Welcome to ATM.")
# p = int(input("Enter your password: "))
# v = int(input("enter your verification code: "))

# if p == 1234 and v == 5678:
#     print("Security Verification Accepted.\n")
    
#     print("Do you want to withdraw or deposit?")
#     choice = input("Enter 'w' for withdraw or 'd' for deposit: ").lower()
    
#     if choice == 'w':
#         amount = int(input("Enter the amount to withdraw (Whole dollar amounts only): "))
        
#         if amount > user_balance:
#             print("Transaction Declined: Insufficient account funds.")
#         else:
#             remaining = amount
#             dispensed_bills = {}
            
#             for bill_value in sorted(atm_inventory.keys(), reverse=True):
              
#                 needed_bills = remaining // bill_value
#                 available_bills = atm_inventory[bill_value]
                
#                 bills_to_give = min(needed_bills, available_bills)
                
#                 if bills_to_give > 0:
#                     dispensed_bills[bill_value] = bills_to_give
#                     remaining -= bills_to_give * bill_value
#                     atm_inventory[bill_value] -= bills_to_give
#             if remaining == 0:
    
#                 user_balance -= amount       
                
#                 print(f"\nTransaction Success! You have withdrawn ${amount:.2f}.")
#                 print("Dispensed Bills:")
#                 for b_val, b_count in dispensed_bills.items():
#                     print(f" - {b_count} x ${b_val} bill(s)")
#             else:
#                 print("\nTransaction Declined: This ATM does not have the correct bill combination to complete this amount.")

#     elif choice == 'd':
#         amount = float(input("Enter the amount to deposit: "))
#         user_balance += amount
#         print(f"You have deposited ${amount:.2f}.")
#         if amount > 10000:
#             print("Note: Deposits over $10,000 may require additional verification.")
            
# else:
#     if p != 1234:
#         print("Incorrect password.")
#     if v != 5678:
#         print("Incorrect verification code.")
#     print("Access Denied.")
































print("========================================================================")
print("=======================  Welcome to My ATM  ============================")
print("Please enter your password and verification code to access your account.")
print("========================================================================")

def verify_credentials(password, verification_code):
    
    correct_password = 1234
    correct_verification_code = 5678

    if password == correct_password and verification_code == correct_verification_code:
        print("Security Verification Accepted.\n")
        return True
        cotinue 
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
password = int(input("Enter your password: "))
verification_code = int(input("Enter your verification code: "))
verified = verify_credentials(password, verification_code)
if password == 1234 and verification_code == 5678:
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

                # print("\nRemaining bills in ATM:")
                # print("$100 =", bill100)
                # print("$50 =", bill50)
                # print("$20 =", bill20)
                # print("$10 =", bill10)
                # print("$5 =", bill5)
                # print("$1 =", bill1)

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
1

