import io_handling as io
import calculation_logic as cl

def split_text(text, delimeter=None):
    """
    Splits text into a list of words based on a delimeter

    Args:
    text(str): the text to be split
    delimeter(str or None): the string value the text will be split on. None = whitespace as the delimeter

    Returns:
    split_text(list): list full words that were in the text
    """
    split_text = text.split(delimeter)
    return split_text


def join_text(text_list):
    """
    Takes a list of words and joins them with the pipe (|) as a delimeter

    Args:
    text_list(list): list full of words

    Returns:
    text(str): a string of words split by the pipe delimeter
    """
    text = "|".join(text_list)
    return text


def create_sorted_dictionary(dictionary):
    """
    Sorts the volume key of a dictionary

    Args:
    dictionary(dict): A dictionary full of series and books

    Returns:
    sorted_dictionary(dict): A dictionary sorted by the volume keys
    """
    key_numbers = []
    sorted_dictionary = {}
    for volume in dictionary:
        volume_list = volume.split()
        key_numbers.append(int(volume_list[1]))  # making values integers allows proper sorting of values (strings don't sort right because they sort off unicode values)
    key_numbers.sort()
    for values in key_numbers:
        volume = "vol " + str(values)
        sorted_dictionary[volume] = dictionary[volume]
    return sorted_dictionary


def add_entry(dictionary):
    """
    Adds a dictionary entry into the book database

    Args:
    dictionary(dictionary): a dictionary filled with book information
    """
    print("If you do not know an answer type NA")
    series_input = input("What is the series name for your book? Type in the name of the book if it is not a series... ").lower()
    split_series = split_text(series_input)
    series = join_text(split_series)
    name_input = input("What is the books name? Type na if the series name is the book name... ").lower()
    split_name = split_text(name_input)
    name = join_text(split_name)
    volume_number = io.verify_vol_input("What is the book's volume? Type 1 if it is not a series... ").lower()
    volume = "vol " + volume_number
    author_input = input("What is the author's name? ").lower()
    split_author = split_text(author_input)
    author = join_text(split_author)
    genres_input = input("What genres is the book? If there is multiple type them in with , between them... ").lower().strip()
    split_genre = split_text(genres_input, ",")
    joined_genres = join_text(split_genre)
    split_genres = split_text(joined_genres)
    genres = "=".join(split_genres)
    if dictionary.get(series) == None:
        try:
            dictionary.update({series: {volume: {"name": name, "author": author, "genre": genres}}})
        except KeyError:
            print("Dictionary or key does not exist\n")
    elif dictionary.get(series) is not None:
        try:
            dictionary[series].update({volume: {"name": name, "author": author, "genre": genres}})
        except KeyError:
            print("Dictionary or key does not exist\n")
    print("Added book to dictionary\n")
    return series


def delete_entry(dictionary):
    """
    Deletes a dictionary entry in the book database

    Args:
    dictionary(dictionary): a dictionary filled with book information
    """
    series_input = input("What is the series name for your book? Type in the name of the book if it is not a series... \n").lower()
    print("If you want to delete the entire series type yes, if you want to move on to a specific book entry type no...")
    choice = io.confirm_entry()
    split_series = split_text(series_input)
    series = join_text(split_series)
    if choice == "yes":
        try:
            deleted_entry = dictionary.pop(series)
            return print(f"Entry Deleted: {deleted_entry}")
        except KeyError:
            print("Entry does not exist")
    volume_number = io.verify_vol_input("What is the book's volume? Type 1 if it is not a series... ").lower()
    volume = "vol" + volume_number
    print(f"Do you want to delete the entry: {dictionary[series][volume]}")
    choice = io.confirm_entry()
    if choice == "yes":
        try:
            dictionary[series].pop(volume)
        except KeyError:
            print("Entry does not exist")
    print("Deleted book from dictionary\n")


def search_for_series(dictionary):
    """
    Searches for a series in a dictionary and returns the series if it exists
    
    Args:
    dictionary(dictionary): a dictionary filled with book information

    Returns:
    Series(str): The name of a book series in the dictionary
    """
    query = input("What Series or book are you looking for? ").lower().strip()
    split_query = split_text(query)
    joined_query = join_text(split_query)
    try:
        for series in dictionary:
            if joined_query == series:
                return series
    except KeyError:
        print("Series is not in your collection\n")


def search_for_volume(series, dictionary):
    """
    Searches for a volume in a certain series
    
    Args:
    series(str): The name of a book series in the dictionary
    dictionary(dictionary): a dictionary filled with book information

    Returns:
    volume(str): The volume of a book within a series (example: vol 1)
    """
    query = input("What volume are you looking for? ").lower().strip()
    volume_query = "vol " + query
    try:
        for volumes in dictionary[series]:
            if volume_query == volumes:
                return volumes
    except KeyError:
        print("Series is not in your collection\n")