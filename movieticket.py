from warnings import showwarning


ticket_price = 1000
print('The Base price of the movie ticket:',ticket_price)
Name_person = 'Sandesh'
age = 24
movie_time = 'Evening'
is_member = True
discount = 400
if Name_person:
	if age >= 18 and movie_time == 'Evening':
		print('Sandesh is Eligible to watch the movie.')
	elif is_member:
		discount = 400
		print('Discount validated!!')

	else:
		discount = 0
		print('Membership required')
else:
	print('Name ?')

ticket_price = 1000 - 400
print('The Price of ticket after discount: Rs.', ticket_price)

if movie_time == 'Morning':
	if age <= 25:
		print('Requires adult pass')

	else:
		print('Adult pass checked')
elif movie_time == 'Evening':
	if age >= 18:
		print('Adult pass checked and passed')
	else:
		print('Not adult')

print('')
print('---Late Night show ticket---')
number_of_seats = 50
price_of_ticket = 10000
show_time = 'Late night'
special_access = True
seat_type = 'premium'
if show_time != 'Evening'and special_access and (age >= 24 or age >= 18):
	print('Late night ticket booking criteria passed')
service_charge = 0
if seat_type == 'Regular':
	service_charge = 0
elif seat_type == 'Gold':
	service_charge = 2
elif seat_type == 'premium':
	service_charge = 3
print('Service Charge for Premium seat:', service_charge)
ticket_with_service = price_of_ticket + service_charge
print('The amount for the ticket is: Rs. ', ticket_with_service)

