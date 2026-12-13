def check_input(dna: str) -> bool:
    """
    Controleert of de input een correcte DNA-string is.
    Accepteert zowel hoofd- als kleine letters.
    """
    dna_letters = 'atgcATGC'
    for letters in dna:
        if letters not in dna_letters:
            return False
            print('This is not a valid dna string')
    return True
    
    dna_letters = 'atgcATGC'
    for letter in dna:
        if letter not in dna_letters:
            return False
    return True
        
    

def transcribe_dna_to_rna(dna: str) -> str:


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