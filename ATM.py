correct_password = "1234"
balance = 5000
attempts_left = 3

while attempts_left >0:
    password = input("Welcome, enter your password:  ")
    if password != correct_password:
        attempts_left -=1
        print (f"Password is incorrect, attempts left : {attempts_left}")
        if attempts_left == 0:
            print("Account has been  blocked!") 
    elif password == correct_password:
        while True:
            main_menu = input("Check Balance '1'\nWithdraw Money '2'\nExit '3'\n")
            if main_menu == "1":
                print(f"Balance:{balance}")
            elif main_menu == "2":
                withdraw_amount = int(input("Enter the amount you want to withdraw: "))
                if withdraw_amount > balance:
                    print("Not enough balance")
                elif withdraw_amount <= balance:
                    balance -=withdraw_amount
                    print(f"Current Balance: {balance}")
            elif main_menu == "3":
                print("Exit....")
                break        
        break