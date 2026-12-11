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
        
    return count
    return cents

if __name__ == '__main__':
    
    count = count_coins(cents)
    print(count)
    cents = int(input('Hoeveel cent heeft u?'))
    
if __name__ == '__main__':
    cents = int(input('Hoeveel cent heeft u?'))
    count = count_coins(cents)
    print(count)