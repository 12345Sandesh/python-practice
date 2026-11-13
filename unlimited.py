citizen = True
age = 25
if citizen:
	if age > 18:
		print('Underaged')
	elif age >= 18:
		print('Still Underaged')
	else:
		print('Adult verified')
print(bool(0))
print(bool(0.0))