categories = ['Fruit', 'vegetables']
fruits = ['apple', 'mango', 'banana', 'carrot']
for category in categories:
    for fuit in fruits:
        print(category, fuit)


secrect_number = 3
guess = 0 
while guess != secrect_number:
    guess = int(input('Guess the number (1 - 6): '))
    if guess != secrect_number:
        print('Wrong number! please try again ')
    else:
        print('Good job you gussed right ')



words = ['sky', 'apple', 'rhythm', 'fly', 'orange']

for word in words:
    for letter in word:
        if letter.lower() in 'aeiou':
            print(f"'{word}' contains the vowel '{letter}'")
            break
    else:
        print(f"'{word}' has no vowels")