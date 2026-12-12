# 1
def split_even(values: list[int]) -> list[list[int]]:
    even = []
    oneven = []
    for getal in values:
        if getal % 2 == 0:
            even.append(char)        # welke lijst? wat voeg je toe?
        else:
            oneven.append(char)
    return [even,oneven]              # je twee lijsten


# 2
def rising_positions(values: list[int]) -> list[int]:
    result = []
    for i in range([0], len(values)):   # eerste positie met een linkerbuur
        if values[i] > values[...]:     # positie van de linkerbuur
            result.append(...)          # positie, niet het getal
    return ...


# 3
def repeat_each(s: str, n: int) -> str:
    result = ""
    for char in s:
        for i in range(char):       # hoe vaak herhalen?
            result += char          # wat plak je erachter?
    return s


# 4
def reverse_word(word: str) -> str:
    result = ""
    for char in word:
        result = ... + ...         # nieuwe letter VOORAAN zetten
    return ...


# 5
def has_all(word: str, letters: str) -> bool:
    for letter in word:             # welke letters controleer je?
        if letter not in letters:      # waar zoek je?
            return False            # er mist er een
    return True                     # niets miste
    
    
    