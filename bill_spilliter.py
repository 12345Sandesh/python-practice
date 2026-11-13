Total_friends = 5
total_bill = 0
#foods 

coke = 500
leomnade = 600
momo = 300
chowmin = 400
total_bill += coke + leomnade + momo + chowmin
print('Total bill:',total_bill)

tip = total_bill * 0.10
print('Bill with tips:',tip)

Final_bill = total_bill + tip
print('Total bill with tip:',Final_bill)

bill_split = Final_bill/Total_friends
print('Each person pays:',bill_split)