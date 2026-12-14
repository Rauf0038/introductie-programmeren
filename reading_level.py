def reading_level(s: str) -> float:
    """
    geeft het leesniveau van een string
    >>> reading_level('Mijn naam is pim')
    9.75
    """
    
    klinkers = 'aeouiAEOUI'
    medeklinkers = 'qwrtypsdfghjklzxcvbnmQWRTYPSDFGHJKLZXCVBNM' 
    spatie = ' '
    count_k = 0
    for char in s:
        if char in klinkers:
            count += 1
    return count_k
    
    count_m = 0
    for char in s:
        if char 