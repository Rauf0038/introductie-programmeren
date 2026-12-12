def reverse_long_words(sentence: str, n: int) -> str:
    result = ""
    woord = ""
    omgekeerd = ""
    for char in sentence:
        if char == " " or char == ".":      # woord is af
            if len(woord) > n:
                result += result + char        # de spatie of punt gaat mee
            else:
                result += ... + char
            woord = ""                   # klaarzetten voor het volgende woord
            omgekeerd = ""
        else:                               # gewone letter
            woord = ... + ...               # letter erachter
            omgekeerd = ... + ...           # letter ervóór
    return result
    
    
    if __name__ == "__main__":
    zin = input("Typ een zin die eindigt met een punt: ")
    n = int(input("Vanaf meer dan hoeveel letters omdraaien? "))
    print(reverse_long_words(zin, n))