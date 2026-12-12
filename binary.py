def check_binary(binary: str) -> bool:
    """
    Controleert of de input een correcte binaire string is,
    dus alleen bestaat uit de tekens '0' en '1'.
    """
    for getal in binary:
        if getal == 0:
            return True
        elif getal == 1:
            return True
    return False


def invert_binary(binary: str) -> str:
    """
    Zet elke '0' om naar een '1' en elke '1' naar een '0'.
    Ga ervan uit dat een valide string wordt gegeven (dus geen
    check aanroepen).
    """
    reverse = []
    for getal in binary:
        if getal == 0:
            reverse += 1
        elif getal == 1:
            reverse == 0
    return reverse
            
    

if __name__ == '__main__':
    binary = input('geef binary getallen:')
    if check_binary(binary):
        reverse = invert_binary(binary)
        print(reverse)
    else:
        print('dit is geen valide binary code')
    <Hoofdprogramma>