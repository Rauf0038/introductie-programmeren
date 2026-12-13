def reverse_long_words(sentence: str, n: int) -> str:
    
    """ 
    een functie die een nieuwe string maakt waarin elk woord uit sentence achterstevoren 
    staat als het langer is dan n letters
    
    >>> reverse_long_words(('dit is een lange zin'), 3)
    ('dit is een egnal zin')
    
    >>> reverse_long_words(('hij doet nu niks'), 8)
    ('hij doet nu niks')
    
    >>> reverse_long_words(('ik heb net gegeten'), 1)
    ('ki beh ten netegeg')
    
    >>> reverse_long_words(('dit is een lange zin'), 3)
    ('dit is een egnal zin')