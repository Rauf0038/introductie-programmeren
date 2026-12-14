def select_not_lower(strs: list[str]) -> list[object]:
    """ 
    verdeeld in 2 dingen wel of niet volledig lower
    >>> select_not_lower(['Roep', 'maar', 'HALLO'])
    [['Roep', 'HALLO'], 1]
    
    >>> select_not_lower(['Roep', 'HALLO'])
    [['Roep', 'HALLO'], 0]
    
    >>> select_not_lower(['roep', 'maar', 'niets'])
    [[], 3]
    
    >>> select_not_lower(['Roep', 'maar', 'HALLO', 'hond'])
    [['Roep', 'HALLO'], 2]
    
    """
    
    
    gekozen = []
    aantal_overgeslagen = 0
    for word in strs:
        if not word.islower():
            gekozen.append(word)
        else:
            aantal_overgeslagen += 1
    return [gekozen,w aantal_overgeslagen]
    
            
            