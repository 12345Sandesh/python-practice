full_dot = '●'
empty_dot = '○'
def create_character(name, curisousity, strength, intelligence, charisma):
    # --- Name validation ---
    if not isinstance(name, str):
        return 'The character name should be a string'
    if name == '':
        return 'The character should have a name'
    if len(name) > 10:
        return 'The character name is too long'
    if ' ' in name:
        return 'The character name should not contain spaces'

    stats = strength, intelligence, charisma

    if not all(isinstance(s, int) for s in stats):
        return 'All stats should be integers'
    if any(s<1 for s in stats):
        return 'All stats should be no less than 1'
    if any(s>4 for s in stats):
        return 'All stats should be no more than 4'
    if  sum(stats) != 7:
        return 'The character should start with 7 points'

    return (
        f'{name}\n'
        f'STR {full_dot * curisousity}{empty_dot * (10 - curisousity)}\n'
        f'STR {full_dot * strength}{empty_dot * (10 - strength)}\n'
        f'INT {full_dot * intelligence}{empty_dot *(10-intelligence)}\n'
        f'CHA {full_dot * charisma}{empty_dot *(10 - charisma)}'
    )

print(create_character('ren',  10, 4, 2, 1))



