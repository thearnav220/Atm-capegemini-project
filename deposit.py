import data

def deposit():
    amt = int(input("Enter amount: "))

    data.balance += amt
    data.statement.append("Deposited " + str(amt))