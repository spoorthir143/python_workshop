
balance=100000
amount=int(input("enter amount to withdrwa:"))
if amount<+balance:
    print("successsfully debited:",amount)
    balance-=amount
    print("new balance:",balance)
else:
    print("insufficient balance")