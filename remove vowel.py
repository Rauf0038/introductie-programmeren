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
            
    return vowelless

if __name__ == '__main__':
    zin = input('Kies een zin:')
    vowelless = vowelless(vowelless)
    print(vowelless)