def reverse_short_words(sentence: str, n: int) -> str:
    
    zin = []
    for teken in sentence:
        if teken == '':
            print(woord)
        else:
            zin.append(teken)
    
    omgekeerd = []
    for word in zin:
        if len(word) > n:
            omgekeerd = teken + omgekeerd
        else: 
            word.append()