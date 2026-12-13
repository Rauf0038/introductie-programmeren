def split_capatilized(strs: list[str]) -> list[list[str]]:
    """
    
    
    
    
    
    
    
    methoofdletter = []
    zonderhoofdletter = []
    
    if strs == '':
        zonderhoofdletter.append(strs)
    for word in strs:
        if word[0].isupper() and word != '':
            methoofdletter.append(word)
    return[methoofdletter,zonderhoofdletter]