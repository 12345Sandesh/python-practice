f_name = 'Bir Bahadur'
m_name = 'Thapa'
l_name = 'Magar'
full_name = f_name +' '+ m_name +' '+ l_name 
#print(full_name)
date_of_birth = str(14) +' '+ 'September'+ ', '+ str(2006)
#print(date_of_birth)
age = 20.00
address = 'Thamel'
address += ', Kathmandu'
#print(address)
age = int(age)
#print(age)
detail = f"""Full Name : {full_name} 
Date of Birth : {date_of_birth}
Address : {address}
"""
print(detail)

employee = detail
position = 'Senior Developer'
date_of_joining = 'Early' + ' '+ str(2020) +' '+  'December' +' '+  str(5)

Employee_card = f'{employee} | Position : {position} | Date Of Join : {date_of_joining}'
print(Employee_card)

print(date_of_joining[ : 5])

#bill splitter

total_friend = 5
total_bill = 0
chowmin = 1000
momo = 10000
pork = 2000
total_bill += chowmin + momo + pork
tip = total_bill * 0.14
total_bill += tip
print('Total bill with tip: ', total_bill)
each_pay = total_bill/total_friend
print('Each pays : ', round(each_pay))
