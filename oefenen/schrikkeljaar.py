
def count_coins(cents: int) -> int:
    """
    Berekent het minimale aantal munten (25, 10, 5 en 1 cent).

    >>> count_coins(41)
    4
    >>> count_coins(50)
    2
    >>> count_coins(17)
    4
    >>> count_coins(0)
    0
    """
    
    coins = 0

    while cents >= 25:
        cents -= 25
        coins += 1

    while cents >= 10:
        cents -= 10
        coins += 1

    while cents >= 5:
        cents -= 5
        coins += 1

    while cents >= 1:
        cents -= 1
        coins += 1

    return coins


if __name__ == '__main__':
    while True:
        try:
            amount = float(input('Hoeveel wisselgeld moet er gegeven worden? '))

            if amount >= 0:
                break

        except ValueError:
            pass

    cents = round(amount * 100)

    print(count_coins(cents))
