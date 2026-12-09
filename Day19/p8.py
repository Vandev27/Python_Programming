def bank_account(balance):
    def deposit(amount):
        nonlocal balance
        balance += amount
        print("Deposited:",amount)
        print("Current balance:",balance)
    def get_balance():
        print("Available balance:",balance)
    return deposit,get_balance

dep,bal = bank_account(15000)
bal()
dep(10000)
dep(20000)

bal()