def alternate_case(s: str) -> str:
    """
    maakt hoofdletters afwisslend beginend bij de 1e 
    
    >>> alternate_case('python')
    ('PyThOn')
    
    >>> alternate_case('')
    ('')
    
    >>> alternate_case('brood')
    ('BrOoD')
    
    >>> alternate_case('hoofd')
    ('HoOfD')
    """
    
    juiste_zin = ''
    for i in (range(len(str))):
        if i == 0:
            juiste_zin = juiste_zin + s[0].upper()
        
        elif i % 2 == 0:
            juiste_zin = juiste_zin + s[i].upper()
        
        elif i % 2 == 1:
            juiste_zin = juiste_zin + s[i].lower()
            
    return(juiste_zin)
            
    
    