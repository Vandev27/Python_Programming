#Build an ATM menu (balance, deposit, withdraw, exit).

def balance(amount):
    print("The amount present in your account: ",amount)

def deposit(amount,dep):
    if dep <= 0:
        print("Deposit must be greater than 0")
        return amount
    else:
        amount = amount + dep
        print("Successfully amount deposited!!")
        return amount

def withdraw(amount,wit):
    if wit <= 0:
        print("withdrawl must be greater than 0")
        return amount
    elif wit > amount:
        print("Sorry for inconvinence,Insufficent amount")
        return amount
    else:
        amount = amount - wit
        print("Successfully amount withdrawled!!")
        return amount

def exit():
    print("Thank you for visiting our alien bank...")
    print("**BE HAPPY ALWAYS**")

amount = 10000

print("!!Welcome to Alien Bank!!")
print("Choose 1 for checking balance")
print("Choose 2 for deposit amount in bank")
print("Choose 3 for withdraw amount from bank")
print("Choose 4 for exit this bank")

inp = int(input())

if inp == 1:
    balance(amount)
    exit()
elif inp == 2:
    dep = float(input("Enter the amount which you want to deposit: "))
    amount = deposit(amount,dep)
    balance(amount)
    exit()
elif inp == 3:
    wit = float(input("Enter the amount which you want to withdraw: "))
    amount = withdraw(amount,wit)
    balance(amount)
    exit()
elif inp == 4:
    exit()
else:
    print("Your choice is invalid!!")
    exit()
