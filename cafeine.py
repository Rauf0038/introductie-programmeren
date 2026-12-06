def calculate_cafeine(coffee: int, tea: int, energy: int, cola: int) -> int:
    """
    Berekent de hoeveelheid cafeine op basis van de hoeveelheid gedronken
      drankjes van het type koffie, thee, energie, en cola.
      
      
    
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
    print(calculate_cafeine(totaal))
