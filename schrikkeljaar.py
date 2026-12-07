def count_coins(cents: int) -> int:
    """
    Berekent het minimale aantal munten (25, 10, 5 en 1 cent)
    waarmee het bedrag `cents` kan worden teruggegeven.
    """
    count = 0
    while cents - 25 >= 0:
        count += 1
        print(cents)
    
        

if __name__ == '__main__':
    if __name__ == '__main__':
    bedrag = -1.0
    while bedrag <= 0:
        bedrag = float(input('Hoeveel wisselgeld ben je verschuldigd? '))
    cents = round(bedrag * 100)
    print(count_coins(cents))