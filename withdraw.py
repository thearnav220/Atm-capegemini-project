import data

def withdraw():
    amt = int(input("Enter amount: "))

    if amt <= data.balance:
        data.balance -= amt
        data.statement.append("Withdrawn " + str(amt))
    else:
        print("Low balance")