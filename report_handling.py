import calculation_logic as cl
import library_manager as lm


def generate_basic_report(dictionary):
    """
    Generates a report with basic statistics and the full list of series and books contained within a dicitonary

    Args:
    dictionary(dict): A dictionary full of series and books

    Returns:
    message(str): A long formatted string a.k.a the report
    """
    message = ""
    message += "==== Basic Report ====\n"
    message += f"Series in your library: {len(dictionary)}\n"
    message += f"Books in your library: {cl.calculate_book_sum(dictionary)}\n"
    return message


def generate_series_report(dictionary):
    """
    Generates a report showing all the series in the dictionary and all the books they contain
    
    Args:
    dictionary(dictionary): a dictionary filled with book information

    Returns:
    message(str): A long formatted string a.k.a the report
    """
    message = "=== Series Owned ===\n"
    for series in dictionary:
        split_series = series.split("|")
        joined_series = " ".join(split_series)
        message += f"== {joined_series} ==\n"
        for volume in dictionary[series]:
            if dictionary[series][volume]["name"] != "na":
                split_name = dictionary[series][volume]["name"].split("|")
                joined_name = " ".join(split_name)
                message += f"{joined_name} : {volume}\n"
            elif dictionary[series][volume]["name"] == "na":
                message += f"{volume}\n"
    return message


def generate_specific_series_report(series, dictionary):
    """
    Generates a report on a single series, its author, genre, and the number of books or volumes it has
    
    Args:
    dictionary(dict): A dictionary full of series and books

    Returns:
    message(str): A long formatted string a.k.a the report
    """
    try:
        split_series = series.split("|")
        joined_series = " ".join(split_series)
        message = f"=== {joined_series} ===\n"
        for volumes in dictionary[series]:
            message += f"== {volumes} ==\n"
            if dictionary[series][volumes]["name"] != "na":
                split_name = dictionary[series][volumes]["name"].split("|")
                joined_name = " ".join(split_name)
                message += f"Name: {joined_name}\n"
            message += f"Genres:\n"
            genres = lm.split_text(dictionary[series][volumes]["genre"], "|")
            for genre in genres:
                specific_genre = lm.split_text(genre, "=")
                printable_genre = lm.join_text(specific_genre)
                message += f"{printable_genre}\n"
        return message
    except KeyError:
        print("You do not own that book or a book from that series")


def generate_vol_report(volume, series, dictionary):
    """
    Generates a report on a specific volume of a book, its author and genre
    
    Args:
    volume(str): The volume of a book within a series (example: vol 1)
    series(str): The name of a book series in the dictionary
    dictionary(dictionary): a dictionary filled with book information

    Returns:
    message(str): A long formatted string a.k.a the report
    """
    try:
        message = f"=== {volume} ===\n"
        delimited_author = dictionary[series][volume]["author"]
        split_author = delimited_author.split("|")
        author = " ".join(split_author)
        message += f"author: {author}\n"
        message += f"Genres:\n"
        genres = lm.split_text(dictionary[series][volume]["genre"], "|")
        for genre in genres:
            specific_genre = lm.split_text(genre, "=")
            printable_genre = lm.join_text(specific_genre)
            message += f"{printable_genre}\n"
        return message
    except KeyError:
        print("You do not own this volume")