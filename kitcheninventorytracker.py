#kitchen items
print('This is the kitchen inventory for sandwitch indgridents')
print('')
available_breads = 4
available_eggs = 2
available_tomato = 2

def check_sandwitch_indgridents():
	total_items = available_breads + available_eggs + available_tomato
	print(f'Kitchen has {total_items} items for sandwitch')
	print(f'{available_breads} breads')
	print(f'{available_eggs} eggs')
	print(f'{available_tomato} tomatos')

check_sandwitch_indgridents()

def use_bread(available_breads, bread_to_use):
	if bread_to_use > available_breads:
		print('Not enough bread for sandwitch')
		return available_breads

	print(f'{bread_to_use} bread used out of available {available_breads} breads')
	return available_breads - bread_to_use

use_bread(available_breads, 2)
print(available_breads)	

def make_sandwitch(available_breads):
	has_enough_bread = available_breads >= 2
	if has_enough_bread:
		available_breads = use_bread(available_breads, 2)
		print('Made great sandwitch today ')

	else:
		print('The kitchen does not have enough bread')

	return available_breads

available_breads = make_sandwitch(available_breads)
print(available_breads)

check_sandwitch_indgridents() #this insures that the bread has actually decreased after being used 