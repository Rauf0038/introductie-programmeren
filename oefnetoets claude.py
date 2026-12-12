import doctest


def split_even(values: list[int]) -> list[list[int]]:
    """
    Verdeel values over twee nieuwe lijsten: eerst even, dan oneven.

    >>> split_even([4, 7, 10, 3])
    [[4, 10], [7, 3]]
    """
    even = []
    oneven = []
    for char in values:
        if char % 2 == 0:
            char.append(even)
        else:
            char.append(oneven)


def rising_positions(values: list[int]) -> list[int]:
    """
    Geef de posities van getallen die groter zijn dan hun linkerbuur.

    >>> rising_positions([3, 5, 2, 8, 8])
    [1, 3]
    """
    if 


def repeat_each(s: str, n: int) -> str:
    """
    Herhaal elk teken van s n keer (loop in een loop, geen *).

    >>> repeat_each('abc', 2)
    'aabbcc'
    """
    for char in s


def reverse_word(word: str) -> str:
    """
    Geef word achterstevoren (geen slicing of reversed).

    >>> reverse_word('lange')
    'egnal'
    """


def has_all(word: str, letters: str) -> bool:
    """
    Geef True als elke letter uit letters in word staat.

    >>> has_all('appel', 'la')
    True
    >>> has_all('kaas', 'la')
    False
    """


if __name__ == "__main__":
    doctest.testmod()