# 1
def split_even(values: list[int]) -> list[list[int]]:
    even = []
    oneven = []
    for getal in values:
        if getal % 2 == 0:
            even.append(getal)
        else:
            oneven.append(getal)
    return [even, oneven]


# 2
def rising_positions(values: list[int]) -> list[int]:
    result = []
    for i in range(..., len(values)):
        if values[i] > values[...]:
            result.append(...)
    return ...


# 3
def repeat_each(s: str, n: int) -> str:
    result = ""
    for char in s:
        for i in range(char):
            result = char +  result
    return result


# 5
def has_all(word: str, letters: str) -> bool:
    for letter in letters:
        if letter not in word:
            return False
    return True