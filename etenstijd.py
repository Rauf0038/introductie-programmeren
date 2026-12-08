def meal(time: str) -> str | None:
    """
    Converteert een tijd-string naar een maaltijd.
    De maaltijd kan zijn "ontbijt", "lunch", "avondeten".
    """
    
    uren , minuten = time.split(':')
    tijd = uren * 60 + minuten
    if 7*60 <= tijd <= 8*60:
        print('Het is tijd voor ontbijt')
    
    if 12*60 <= tijd <= 13*60:
        print('Het is tijd voor lunch')
        
    if 18*60 <= tijd <= 19*60:
        print('Het is tijd voor het diner')
        
    
    
    
if __name__ == '__main__':
    <Vraag hier de gebruiker om invoer, roep je functie aan en print het antwoord>
    time
    