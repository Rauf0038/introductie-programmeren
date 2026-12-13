def select_containing(words: list[str], letters: str) -> list[str]:
    
    
    for word in words:
        for letter in letters:
            if letter in word:
                