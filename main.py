
from statement import statement
from Withdraw_Money import withdraw
from Display_Balance import display
from deposite_money import deposite 

def atm ():
    while True :
        print(" welcome to the ATM \n")
        print(" 1. Check balance \n ")
        print(" 2. Deposite Money \n")
        print(" 3. See Mini Statement \n")
        print(" 4. Withdraw Your Money\n")
        print(" 5. Exit")
        


        choice = (input("Enter your choice "))
        if choice.isdigit():
            choice = int(choice)

            if choice == 1 : display()
            elif choice == 2 : deposite()
            elif choice == 3 : statement()
            elif choice == 4 : withdraw()
            elif choice == 5 : print("Thank You ...")
            break 
        else : print("Invalid Input .")

atm()