def longest_run(s: str) -> int:
    """
    langste streak van 1 teken
    >>> longest_run('aaabccccd')
    4
    """
    
    
    vorige = ''
    huidge = 0
    
    
    
    
    
    
    if s == '':
        antwoord = 0
        
    for char in s.lower():
        