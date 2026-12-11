def count_coins(cents: int) -> int:
    """
    Berekent het minimale aantal munten (25, 10, 5 en 1 cent)
    waarmee het bedrag `cents` kan worden teruggegeven.
    """
    count = 0
    while cents >= 25:
        count += 1
        cents = cents - 25
        
    while cents >= 10:
        count += 1
        cents = cents - 10
        
    while cents >= 5:
        count += 1
        cents = cents - 5
    
    while cents >= 1:
        count +=1
        cents = cents - 1
        
    return count
    return cents


if __name__ == '__main__':
    cents = int(input('Hoeveel cent heeft u?'))
    count = count_coins(cents)
    print(count)