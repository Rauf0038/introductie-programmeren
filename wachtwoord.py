def check_length(password: str) -> bool:
    """
    Controleer of het wachtwoord minstens 8 karakters bevat.
    """
    return len(password) >= 8


def check_letter(password: str) -> bool:
    """
    Controleer of het wachtwoord zowel een grote als een
    kleine letter bevat.
    Gebruik een loop om door password te lopen.
    """
    heeft_hoofdletter = False
    heeft_kleine_letter = False

    for char in password:
        if char.isupper():
            heeft_hoofdletter = True
        if char.islower():
            heeft_kleine_letter = True

    return heeft_hoofdletter and heeft_kleine_letter


def check_number(password: str) -> bool:
    """
    Controleer of het wachtwoord een cijfer bevat.
    Gebruik een loop om door password te lopen.
    """
    for char in password:
        if char.isdigit():
            return True
    return False


def check_password(password: str) -> bool:
    """
    Controleer of aan alledrie de eisen is voldaan.
    """
    if not check_length(password):
        return False
    if not check_letter(password):
        return False
    if not check_number(password):
        return False
    return True


if __name__ == '__main__':
    print(check_password("Welkom123"))    # True
    print(check_password("kort1A"))      # False (te kort)
    print(check_password("allemaalklein1"))  # False (geen hoofdletter)
    print(check_password("GeenCijfers"))  # False (geen cijfer)