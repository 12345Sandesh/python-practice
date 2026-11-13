f_name = 'Sandesh'
l_name = 'Magar'
full_name = f_name + ' ' + l_name 
# print(full_name)
age = 20
address = 'lainchour'
address += ',Nepal'
# print(address)
details = f'My name is {full_name}. I am {age} years old and i live in {address}.'
# print(details)
 # print(type(f_name))
Employee = full_name 
Employee_age = 20
Employee_address = address
Employee_position = 'Software Engineer'
Employee_JOD = 'New Year 2023-03-24'
Employee_card = f'Name : {Employee} | Age : {Employee_age} | Address : {Employee_address} | Positon : {Employee_position} | Joined Date : {Employee_JOD[8:]}'
print(Employee_card)
