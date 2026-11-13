#main function

def caesar(text, shift, encrypt = 'True'):
	if not isinstance(shift, int) or isinstance(shift, bool):
		return 'Shift should be integer.'

	if shift < 1 or shift > 25:
		return 'Shift should be between the number 1 and 25'

	if not encrypt:
		return "Please provide encrypted message to decrypt."

	alphabet = 'abcdefghijklmnopqrstuvwxyz'
	shifted_alphabet = alphabet[shift:] + alphabet[:shift]
	translation_table = str.maketrans(alphabet, shifted_alphabet)
	return text.translate(translation_table)

def encrypt(text, shift):
	return caesar(text, shift)

text = a = input(str('Enter the message to encrypt.'))
shift = b = int(input('Enter the shift to be made:'))

encrypted_text = caesar(a,b)
print(encrypted_text)