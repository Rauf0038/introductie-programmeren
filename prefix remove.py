def reverse_short_words(sentence: str, n: int) -> str:
    
    zin = []
    woord = ''
    for teken in sentence:
        if teken == ' ':
            print(woord)
        else:
            zin.append(teken)
    
    omgekeerd = []
    omgedraaidezin
    for word in zin:
        if len(word) > n:
            omgekeerd = teken + omgekeerd
            omgedraaidezin.append(word)
        else: 
            omgedraaidezin.append(word)
            
    return omgedraaidezin    