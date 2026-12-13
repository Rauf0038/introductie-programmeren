vowel = 'aeouiAEOUI'

def vowelles(vowelless: str): 
    vowelless = ''
    for char in zin:
        if char not in vowel:
            vowelless = vowelless + char
            
    return vowelless

if __name__ == '__main__':
    zin = input('Kies een zin:')
    vowelless = def vowelless(vowelless)
    print(vowelless)
        