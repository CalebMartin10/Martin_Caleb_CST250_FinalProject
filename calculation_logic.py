def calculate_book_sum(dictionary):
    """
    Calculates how many books are contained inside a dictionary

    Args:
    dictionary(dict): A dictionary full of series and books

    Returns:
    book_count(int): The number of books contained in the dictionary
    """
    book_count = 0
    for series in dictionary:
        book_count += len(dictionary[series])
    return book_count