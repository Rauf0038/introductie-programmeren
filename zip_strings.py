def select_palindromes(strs: list[str])-> list[str]:
    
    for word in strs:
        for char in word:
            omgedraaid = []
            omgedraaid += char