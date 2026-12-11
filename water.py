def count_coins(cents: int) -> int:
    """
    Berekent het minimale aantal munten (25, 10, 5 en 1 cent)
    waarmee het bedrag `cents` kan worden teruggegeven.
    """
    count = 0
    if cents >= 25:
        count += 1
        cents = cents - 25
        
    if cents >= 10:
        count += 1
        cents = cents - 10
        
    if cents >= 5:
        count += 1
        cents = cents - 5
    
    if cents >= 1:
        count +=1
        cents = cents - 1
    
    return cents

if __name__ == '__main__':
    <Vraag om het bedrag tot het geldig is, zet het om naar centen,
    roep de functie aan en print het aantal munten>
    
    
    print(count)
    cents = input('Hoeveel cent heeft u?')
    