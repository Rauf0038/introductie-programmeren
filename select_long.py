def select_long(strs: list[str], n: int) -> list[object]:
    """
    Schrijf een functie die een nieuwe lijst geeft met daarin 
    alleen de strings uit strs die langer zijn dan n tekens, en die telt
    hoeveelstrings zijn overgeslagen omdat ze niet langer zijn.
    
    >>> select_long(['appel', 'kiwi', 'banaan'], 4)
    [['appel', 'banaan'], 1]
    
    >>> select_long([], 4)
    [[], 0]
    
    >>> select_long(['appel', 'kiwi', 'banaan'], 0)
    [['appel', 'banaan', 'kiwi'], 0]
    
    >>> select_long(['greep', 'fiets', 'brood'], 5)
    [[], 3]
    """
    
    
    count = 0
    ismeer = []
    for word in strs:
        if len(word) <= n:
            count += 1
        else:
            meer.append(word)
            
    return [meer, count]
        
        
        