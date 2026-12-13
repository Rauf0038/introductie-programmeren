import doctest


def check_input(dna: str) -> bool:
    """
    Controleert of de input een correcte DNA-string is.
    Accepteert zowel hoofd- als kleine letters.

    >>> check_input('ATGC')
    True
    >>> check_input('atgc')
    True
    >>> check_input('AtGc')
    True
    >>> check_input('ATXC')
    False
    >>> check_input('ATG C')
    False
    >>> check_input('')
    True
    """
    dna_letters = 'atgcATGC'
    for letter in dna:
        if letter not in dna_letters:
            return False
    return True


def transcribe_dna_to_rna(dna: str) -> str:
    """
    Schrijft een string met DNA-elementen in hoofd- en/of kleine
    letters om naar een string met RNA-elementen (als hoofdletters).
    Ga ervan uit dat een valide string wordt gegeven (dus geen
    check aanroepen).

    >>> transcribe_dna_to_rna('ATGC')
    'UACG'
    >>> transcribe_dna_to_rna('atgc')
    'UACG'
    >>> transcribe_dna_to_rna('AaTtGgCc')
    'UUAACCGG'
    >>> transcribe_dna_to_rna('')
    ''
    """
    rna = ''
    for letter in dna.upper():
        if letter == 'A':
            rna += 'U'
        elif letter == 'T':
            rna += 'A'
        elif letter == 'G':
            rna += 'C'
        elif letter == 'C':
            rna += 'G'
    return rna


if __name__ == '__main__':
    dna = input('Geef een DNA-string: ')
    if check_input(dna):
        RNA = transcribe_dna_to_rna(dna)
        print(RNA)
    else:
        print('This is not a valid dna string')

python3 -m doctest -v DNA.py