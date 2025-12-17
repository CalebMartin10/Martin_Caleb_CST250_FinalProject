import io_handling as io
import library_manager as lm
import report_handling as rh


if __name__ == "__main__":
    while True:
        book_database = io.load_json_data("book_database.json")
        print("====== Book Manager ======\n")
        print("What operation would you like to do?\n" \
        "1: Add an Entry\n" \
        "2: Delete an Entry\n" \
        "3: Display a Series or Book\n" \
        "4: Display all Books in Your Library\n" \
        "5: Generate a Statistics Report\n" \
        "6: Exit Program\n")
        choice = io.verify_vol_input("Answer must be the numbers 1-5... ")
        if choice == "1":
            series = lm.add_entry(book_database)
            sorted_dictionary = lm.create_sorted_dictionary(book_database[series])
            book_database[series].clear()
            book_database[series].update(sorted_dictionary)
            io.write_json_data("book_database.json", book_database)
        elif choice == "2":
            lm.delete_entry(book_database)
            io.write_json_data("book_database.json", book_database)
        elif choice == "3":
            print("Do you want to search for a specific series or book without volume numbers? ")
            confirmation = io.confirm_entry()
            if confirmation == "yes":
                series = lm.search_for_series(book_database)
                message = rh.generate_specific_series_report(series, book_database)
            io.write_to_txt_file(message)
            if confirmation == "no":
                series = lm.search_for_series(book_database)
                volume = lm.search_for_volume(series, book_database)
                message = rh.generate_vol_report(volume, series, book_database)
                io.write_to_txt_file(message)
            print("Generated Report Successfully\n")
        elif choice == "4":
            message = rh.generate_series_report(book_database)
            io.write_to_txt_file(message)
            print("Generated Report Successfully\n")
        elif choice == "5":
            message = rh.generate_basic_report(book_database)
            io.write_to_txt_file(message)
            print("Generated Report Successfully\n")
        else:
            break