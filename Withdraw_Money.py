import util 

def withdraw():
    amount = (int(input("Enter the amount you want to withraw .")))
    if amount > util.balance :
        print("Insifficient Balance")
    else :
        util.balance -= amount
        util.transactions.append(f"withdraw : {amount}" )
        print("Withdraw Successfully")
