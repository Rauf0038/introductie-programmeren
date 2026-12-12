def select_containing(words: list[str], letters: str) -> list[str]:
    result = []

    for word in words:
        contains_all = True

        for letter in letters:
            if letter not in word:
                contains_all = False
                break

        if contains_all:
            result.append(word)

    return result


print(select_containing(["kaas", "appel", "vla"], "la"))

python -m doctest -v programma.py
