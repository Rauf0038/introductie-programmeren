def longest_run(s: str) -> int:
    """
    langste streak van 1 teken
    >>> longest_run('aaabccccd')
    4
    """
    
    
    vorige = ''
    huidige_reeks = 0
    langste_reeks = 0
    huidge_letter = ''
    langste_letter = ''
    
    for teken in s:
        if teken == vorige:
            huidige_reeks += 1
            huid
        else:
            huidige = 1
        
        if huidige_reeks > langste_reeks:
            langste = huidige_reeks
            
        teken = vorige
        
    return langste_reeks
    
    
    
    
    
    
    if s == '':
        antwoord = 0
        
    for char in s.lower():
        