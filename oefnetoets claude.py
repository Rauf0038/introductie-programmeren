def reverse_long_words(sentence: str, n: int) -> str:
    result = ""
    woord = ""
    omgekeerd = ""
    for char in sentence:
        if char == " " or char == ".":      # woord is af
            if len(woord) > n:
                result += omgekeerd + char
            else:
                result += woord + char
            woord = ""                      # klaar voor het volgende woord
            omgekeerd = ""
        else:                               # gewone letter
            woord = woord + char            # letter erachter
            omgekeerd = char + omgekeerd    # letter ervóór
    return result
    
if __name__ == "__main__":
    zin = input("Typ een zin die eindigt met een punt: ")
    n = int(input("Vanaf meer dan hoeveel letters omdraaien? "))
    print(reverse_long_words(zin, n))
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
def select_containing(words: list[str], letters: str)-> list[str]:
    
    heeft = []
    for word in words:
            for char in letters:
                if char in word:
                    heeft.append(word)
    return heeft
        
        
        for word in words:
    goed = ...            # beginwaarde
    for letter in letters:
        if ...:           # wanneer gaat het mis?
            goed = ...
    if goed:
        ...



