def calculate_cafeine(coffee: int, tea: int, energy: int, cola: int) -> int:
    """
    Berekent de hoeveelheid cafeïne in mg op basis van de hoeveelheid
    gedronken drankjes van het type koffie, thee, energie en cola.

    $ python3 cafeine.py
    Hoeveel koppen koffie? 2
    Hoeveel koppen thee? 1
    Hoeveel energiedrankjes? 0
    Hoeveel glazen cola? 0
    Je krijgt 225 mg cafeïne binnen.

    $ python3 cafeine.py
    Hoeveel koppen koffie? 2
    Hoeveel koppen thee? 0
    Hoeveel energiedrankjes? 2
    Hoeveel glazen cola? 0
    Je krijgt 340 mg cafeïne binnen.

    $ python3 cafeine.py
    Hoeveel koppen koffie? 0
    Hoeveel koppen thee? 0
    Hoeveel energiedrankjes? 0
    Hoeveel glazen cola? 1
    Je krijgt 40 mg cafeïne binnen.

    $ python3 cafeine.py
    Hoeveel koppen koffie? 5
    Hoeveel koppen thee? 0
    Hoeveel energiedrankjes? 0
    Hoeveel glazen cola? 0
    Je krijgt 450 mg cafeïne binnen.

    >>> calculate_cafeine(2, 1, 0, 0)
    225
    >>> calculate_cafeine(2, 0, 2, 0)
    340
    >>> calculate_cafeine(0, 0, 0, 1)
    40
    >>> calculate_cafeine(5, 0, 0, 0)
    450
    """
    return coffee * 90 + tea * 45 + energy * 80 + cola * 40


if __name__ == '__main__':
    coffee = int(input('Hoeveel koppen koffie? '))
    tea = int(input('Hoeveel koppen thee? '))
    energy = int(input('Hoeveel energiedrankjes? '))
    cola = int(input('Hoeveel glazen cola? '))
    totaal = calculate_cafeine(coffee, tea, energy, cola)
    print('Je krijgt', totaal, 'mg cafeïne binnen.')