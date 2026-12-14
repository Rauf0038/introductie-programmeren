def split_by_parity(ints: list[int]) -> list[list[int]]:
    """
    splits parameters op even en oneven
    >>> split_by_parity[1,2,3,4]
    [[2,4], [1,3]]
    >>> split_by_parity[]
    [[], []]
    >>> split_by_parity[2,4]
    [[2,4], []]
    >>> split_by_parity[1,2,3,4,5,6,7,8,99]
    [[2,4,6,8], [1,3,5,7,99]]
    """
    
    even = []
    oneven = []
    for int in ints:
        if int % 2 == 0:
            even.append(int)
        else:
            oneven.append(int)
    return[even, oneven]