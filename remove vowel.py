def vowelless(vowelless: str) -> str: 
    """
    Haalt de klinkers uit een zin
    
    >>>vowelless('abcdef')
    'bcdf'
    
    >>>vowelless('hijk')
    'hjk'
    
    >>>vowelless('aaaaaaaa')
    ''
    
    >>>vowelless('fffff')
    'fffff'
    
    >>>vowelless('')
    ''
    
    """
    
    
    
    vowel = 'aeouiAEOUI'
    klinkerloos = ''
    for char in zin:
        if char not in vowel:
            klinkerloos = klinkerloos + char
            
    return klinkerloos

if __name__ == '__main__':
    zin = input('Kies een zin:')
    klinkerloos = vowelless(vowelless)
    print(klinkerloos)