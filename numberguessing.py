secret_number = 3
guess = ''
while guess != secret_number:
    try:
        guess = int(input('Guess the number ( 1 - 9 ) : '))

    except ValueError:
        print('Input just whole number')
    if guess == secret_number:
        print('Congrats! you guessed correct')
    else:
        print('Try again !!')
    
