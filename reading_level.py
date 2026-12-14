def reading_level(s: str) -> float:
    """
    geeft het leesniveau van een string
    >>> reading_level('Mijn naam is pim')
    9.75
    >>> reading_level('Python')
    24.0
    >>> reading_level('aap')
    -3.0
    >>> reading_level('De kat slaapt')
    11.0
    """
    
    klinkers = 'aeoui'
    medeklinkers = 'qwrtypsdfghjklzxcvbnm' 
    spatie = ' '
    count_k = 0
    count_s = 0
    count_m = 0
    for char in s.lower():
        if char in klinkers:
            count_k += 1
        elif char in medeklinkers:
            count_m += 1
        elif char in spatie:
            count_s += 1
    
    aantal_woorden = count_s + 1
    aantal_letters = count_m + count_k
    gemiddelde_woordlengte = aantal_letters / aantal_woorden
    
    leesniveau = (count_m - count_k) * gemiddelde_woordlengte
    return round(leesniveau, 2)
    
            
            
            
            
            
            
            
            
            
            
            
            