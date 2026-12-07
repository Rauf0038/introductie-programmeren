def is_acidic(ph: float) -> bool:
    """
    Geeft True als de pH-waarde zuur is (lager dan 7.0), anders False.

    >>> is_acidic(3.0)
    True
    >>> is_acidic(7.0)
    False
    >>> is_acidic(9.5)
    False
    """
    if ph < 7.0:
        return True
    else:
        return False


if __name__ == '__main__':
    ph = float(input("Geef een pH-waarde: "))
    if is_acidic(ph):
        print("Het is een zuur")
    else:
        print("Het is een base")