def travel_costs(km: int) -> float:
    """
    Bepaalt de vervoerskosten op basis van de te rijden afstand
    naar de accomodatie (tel `km` twee keer voor heen en terug).
    """
    travel_costs = km * 2 * 0.13

def overnight_costs(nights: int) -> float:
    """
    Bepaalt de overnachtingskosten op basis van het aantal nachten
    dat je op vakantie gaat.
    """
    overnight_costs = nights * 60

def total_costs(km: int, nights: int) -> int:
    """
    Bepaalt de totale kosten op basis van de afstand en het aantal
    nachten en rondt af naar hele euro's.
    Deze functie delegeert zoveel mogelijk werk naar de andere
    twee functies (roep die dus hier aan).
    """
    total_costs = travel_costs(km) + overnight_costs(nights)
    
if __name__ == '__main__':
    km = int(input('hoe ver is de heenreis: '))
    nights = int(input('hoeveel nachten verblijf je: '))
    print(total_costs(km, nights))
    
    
    
    
    

def travel_costs(km: int) -> float:
    """
    Bepaalt de vervoerskosten op basis van de te rijden afstand
    naar de accommodatie (tel km twee keer voor heen en terug).
    """
    travel_costs = km * 2 * 0.13
    return travel_costs


def overnight_costs(nights: int) -> float:
    """
    Bepaalt de overnachtingskosten op basis van het aantal nachten
    dat je op vakantie gaat.
    """
    overnight_costs = nights * 60
    return overnight_costs


def total_costs(km: int, nights: int) -> int:
    """
    Bepaalt de totale kosten op basis van de afstand en het aantal
    nachten en rondt af naar hele euro's.
    """
    total_costs = travel_costs(km) + overnight_costs(nights)
    return round(total_costs)


if __name__ == '__main__':
    km = int(input('hoe ver is de heenreis: '))
    nights = int(input('hoeveel nachten verblijf je: '))
    print(total_costs(km, nights))
