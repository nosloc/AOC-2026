import sys
from aoc_2026 import day1    

def main():
    day_number, options = parse_args(sys.argv[1:])
    print(day_number, options)


def parse_args(argv):
    argc = len(argv) 
    options = {}
    if argc == 0:
        print("Bonjour")
    else:
        string_value = argv[0]
        day_number = to_int(string_value, f"Invalid day number reveived: {string_value}")

        if argc > 1:
            options = parse_options(option_list=argv[1:], day_number=day_number)

    return day_number, options


def parse_options(option_list, day_number):
    options = {}
    for index in range(len(option_list)):
        entry = option_list[index]
        if entry == "-t":
            test_file = f"day{day_number}.json"
            if index + 1 < len(option_list):
                next_entry = option_list[index+1]
                if not next_entry.startswith("-"): 
                    test_file = f"{next_entry}.json"
                    index += 1
            options["test_file"] = test_file
            
        else: 
            print(f"Unrecognised option \"{entry}\"")
    return options







def to_int(string_value, error_message):
    try:
        return int(string_value)
    except ValueError:
        raise ValueError(error_message)




    
