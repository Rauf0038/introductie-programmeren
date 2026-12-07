def calculate_years(start_size: int, end_size: int) -> int:
    """
    Berekent het aantal jaar dat het duurt voor de populatie om
    end_size te bereiken.
    """
    end_size = start_size * n * 13/12
    years = end_size / ((13/12) * start_size)

if __name__ == '__main__':
    start_size = int(input('Wat is de startgrootte: '))
    end_size = int(input('Wat is de eindgrootte: '))
    print(calculate_years.ceil(years))