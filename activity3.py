def tip_waiter(bill_amt,tip):
    total = bill_amt*(1+0.01*tip)
    return total
print(tip_waiter(300,20))
 