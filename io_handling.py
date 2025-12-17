import json

def load_json_data(json_file):
    """
    Loads JSON data from a JSON file
    
    Args:
    json_file: A JSON file

    Returns:
    book_database (dict, list, etc.): The python object parsed from the JSON data. Is whatever the JSON data was
    """
    try:
        with open(json_file, "r") as file:
            book_database = json.load(file)
    except FileNotFoundError:
        print(f"{file} does not exist")
    except json.decoder.JSONDecodeError:
        print(f"Your JSON file currently has no data in it")
        book_database = {}
    return book_database


def write_json_data(json_file, data):
    """
    Writes Python Objects to a JSON file
    
    Args:
    json_file: A JSON file
    """
    try:
        with open(json_file, 'w') as file:
            json.dump(data, file, indent=4)
            print("Wrote data to file")
    except FileNotFoundError:
        print(f"{file} could not be found")
    except IOError:
        print(f"You do not have proper authority to write to file")


def write_to_txt_file(message):
    """
    takes messages and writes them to a text file

    Args:
    messages (str): a string filled with the words you want to write
    """
    with open("library_report.txt", "w") as file:
        print(message, file=file)


def verify_vol_input(message):
    """
    Verifies that user input is a whole number

    Args:
    message(str): the user input as a string

    Return:
    vol(str): volume number as a string
    """
    while True:
        try:
            vol = int(input(message))
            return str(vol)
        except ValueError:
            print("Input must be a whole number")


def confirm_entry():
    """
    Confirms if the user wants to chose the entry or continue inputing values

    Args:
    entry(str): The entry they have chosen so far

    Returns:
    choice(str): a string with the user's choice (yes or no)
    """
    while True:
        user_choice = input(f"Type in Yes or No \n").lower().strip()
        if user_choice == "yes":
            return user_choice
        elif user_choice == "no":
            return user_choice
        else:
            print("Selection must be Yes or No")