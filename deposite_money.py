import util

def deposite ():
    amount = int(input(("Enter the amount you want to deposite .")))
    util.balance += amount
    util.transactions.append(f"Deposited: {amount}")
    print("Transection Completed .")
    print("now the avaolable amount in your account is : " , util.balance)

