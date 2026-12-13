def split_capatilized(strs: list[str]) -> list[list[str]]:
    """
    maakt 2 lijsten
    >>> split_capatilized(['Amsterdam', fiets])
    [[Amsterdam],[fiets]]
    """
    
    
    
    
    
    
    methoofdletter = []
    zonderhoofdletter = []
    for word in strs:
        if word[0].isupper() and word != '':
            methoofdletter.append(word)
        else:
            zonderhoofdletter.append(word)
    return[methoofdletter,zonderhoofdletter]