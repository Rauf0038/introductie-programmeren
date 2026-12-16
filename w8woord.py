def check_length(password: str) -> bool:
    """
    Controleer of het wachtwoord minstens 8 karakters bevat.

    >>> check_length('abcdefgh')
    True
    >>> check_length('abcdefg')
    False
    >>> check_length('')
    False
    >>> check_length('abcdefghijk')
    True
    """
    if len(password) >= 8:
        return True
    return False

def check_letter(password: str) -> bool:
    """
    Controleer of het wachtwoord zowel een grote als een
    kleine letter bevat.
    Gebruik een loop om door password te lopen.

    >>> check_letter('Hallo')
    True
    >>> check_letter('hallo')
    False
    >>> check_letter('HALLO')
    False
    >>> check_letter('')
    False
    """
    for char in password:
        if char.islower():
            if char.isupper():
                return True
    return False
        
    
    
def check_number(password: str) -> bool:
    """
    Controleer of het wachtwoord een cijfer bevat.
    Gebruik een loop om door password te lopen.

    >>> check_number('abc1')
    True
    >>> check_number('abc')
    False
    >>> check_number('')
    False
    >>> check_number('123')
    True
    """
    for char in password:
        if char == int:
            return True
    return False

def check_password(password: str) -> bool:
    """
    Controleer of aan alledrie de eisen is voldaan.

    >>> check_password('Welkom123')
    True
    >>> check_password('Welkom1')
    False
    >>> check_password('welkom123')
    False
    >>> check_password('')
    False
    """
    if check_length(password) and check_letter(password) and check_number(password):
        return True
    return False

if __name__ == '__main__':
    password = input('kies een wachtwoord:')
    if check_password == True:
        print('je wachtwoord is goed')
    else:
        print('je wachtwoord voldoet niet')