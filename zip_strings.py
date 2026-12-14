def select_palindromes(strs: list[str])-> list[str]:
    """
    geef een lijst terug met de palindromes
    
    >>> select_palindromes(['lepel', 'spoon', 'ada', 'Raar'])
    ['lepel', 'ada']
    
    >>> select_palindromes(['lepel', 'spoon', 'ada', 'Raar'])
    ['lepel', 'ada']
    
    >>> select_palindromes(['lepel', 'spoon', 'ada', 'Raar'])
    ['lepel', 'ada']
    
    >>> select_palindromes(['lepel', 'spoon', 'ada', 'Raar'])
    ['lepel', 'ada']
    
    
    palindromes = []
    for word in strs:
        omgedraaid = '' 
        for char in word:
            omgedraaid += char
        
        if omgedraaid = word:
            palindromes.append(word)
    
    return palindromes
            