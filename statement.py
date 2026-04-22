
import util

def statement():
    print("Mini Statement:")
    for t in util.transactions:
        print("-", t)
    print("Current Balance:", util.balance)