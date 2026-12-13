def select_containing(words: list[str], letters: str) -> list[str]:
    
    contains = []
    for word in words:
        for letter in letters:
            if letters in word:
                contains.append(word)
            elif letters == '':
                contains.append(word)
    return contains
                
                