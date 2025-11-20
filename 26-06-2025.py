users = {
    "12345678901": ["user1", 5000, 1234],
    "12345678902": ["user2", 500, 4567],
    "12345678903": ["user3", 15000, 9870],
    "12345678904": ["user4", 1000, 3789],
    "12345678905": ["user5", 600, 1470]
}

print("***Welcome to ATM***")
print()

user_account = input("Enter your account number: ")
transcations=[]
if user_account in users:
    max_attempts = 3
    attempt = 1
    active_session = False

    while attempt <= max_attempts:
        user_pin = int(input("Enter your PIN: "))
        if user_pin == users[user_account][-1]:
            print("Login successful. You can proceed with the transactions.")
            active_session = True
            break
        else:
            remaining_attempts = max_attempts - attempt
            if remaining_attempts == 0:
                print("Account Locked. Visit your branch.")
            else:
                print(f"Incorrect PIN. You have {remaining_attempts} attempts left.")
            attempt += 1

    while True  and active_session:
        print("\nChoose any option from the given:")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Transaction History")  
        print("4. Balance Enquiry")
        print("5. PIN Change")            
        print("6. Exit")
        choice = int(input("Enter your choice: "))

        if choice == 1:
            amount = int(input("Enter the amount you want to deposit: "))
            if amount <= 0:
                print("Invalid amount")
            else:
                users[user_account][1] += amount
                print("Amount deposited.")
                transcations.append(f"{amount}deposited")
                print(f"Balance is {users[user_account][1]}")

        elif choice == 2:
            amount=int(input("Enter the amount to Withdraw:  "))
            if amount<=users[user_account][1]:
                users[user_account][1]-=amount
                print("please collect your cash")
                transcations.append(f"{amount}withdraw")
                print(f"Balance is {users[user_account][1]}")
            else:
                print("Insufficient funds")
        elif choice == 3:
                    for transcations in transcations:
                        print(transcations)
        elif choice == 4:
             print(f"Balance is {users[user_account][1]}")
            
        elif choice == 5:
             userpin=int(input("Enter your current PIN: "))
             if userpin==users[user_account][-1]:
                         new_pin=int(input("please enter your new pin: "))
                         confirm=int(input("please confirm your pin:  "))
                         if new_pin==confirm:
                                    users[user_account][-1]=new_pin
                                    print("pin changed")
                         else:
                            print("pin confirmation unsucessful")
             else: 
                print("Invalid pin")
        elif choice == 6:
            print()
            print("Thank you.visit again")
            print()
            break

        else:
            print("Invalid Choice.")
else:
    print("Invalid account.")




















































    
