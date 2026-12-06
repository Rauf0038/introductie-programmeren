def calculate_cafeine(coffee: int, tea: int, energy: int, cola: int) -> int:
    """
    Berekent de hoeveelheid cafeine op basis van de hoeveelheid gedronken
          drankjes van het type koffie, thee, energie, en cola.
          
          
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
    """
    
    colcaf = cola * 40
    kofcaf = koffie * 90
    thecaf = thee * 45
    energiecaf = energy * 80
    totaal = energiecaf + colcaf + thecaf + kofcaf
    
    
if __name__ == '__main__':
    thee = int(input('hoeveel glazen thee drink je per dag?'))
    koffie = int(input('hoeveel koppen koffie drink je per dag?'))
    energiedrankjes = int(input('hoeveel blikjes energy drink je per dag?'))
    cola = int(input('hoeveel glazen cola drink je per dag?'))
        totaal = energiecaf + colcaf + thecaf + kofcaf

    print(calculate_cafeine(totaal))
