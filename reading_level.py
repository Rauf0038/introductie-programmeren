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
    count_s = 0
    count_m = 0
    for char in s:
        if char in klinkers:
            count_k += 1
        elif char in medeklinkers:
            count_m += 1
        elif char in spatie:
            count_s += 1
    return count_k and count_m and count_s
    
    count_m = 0
    for char in s:
        if char in medeklinkers:
            count_m += 1
    return count_m
    
    count_s = 0
    for char in s:
        if char == spatie:
            count_s += 1
    return count_s
    
    echte_aantal = count_s + 1
    
    leesniveau = (count_m - count_k) * echte_aantal
    
            
            
            
            
            
            
            
            
            
            
            
            