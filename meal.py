def main():
    # Prompt the user for the time
    time_str = input("Time: ")
    
    # Convert the input to a float (hours)
    hours = convert(time_str)
    
    # Check which meal it is
    if 7 <= hours <= 8:
        print("breakfast time")
    elif 12 <= hours <= 13:
        print("lunch time")
    elif 18 <= hours <= 19:
        print("dinner time")
    # If it's not meal time, do nothing


def convert(time):
    """
    Converts a time string in 24-hour format to a float in hours.
    Examples:
        "7:30" -> 7.5
        "12:15" -> 12.25
    """
    # Split hours and minutes
    hours_str, minutes_str = time.split(":")
    hours = int(hours_str)
    minutes = int(minutes_str)
    
    # Convert minutes to a fraction of an hour
    return hours + minutes / 60


if __name__ == "__main__":
    main()
