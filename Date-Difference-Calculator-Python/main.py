from datetime import datetime

def display_menu():
    print("\n--- Date Difference Calculator ---")
    print("1. Enter Dates and Calculate Difference")
    print("2. Exit")

def validate_date(date_str):
    try:
        return datetime.strptime(date_str, "%d-%m-%Y")
    except ValueError:
        return None

def calculate_difference(date1, date2):
    return abs((date2 - date1).days)

def main():
    while True:
        display_menu()
        choice = input("Enter your choice: ")

        if choice == '1':
            date_str1 = input("Enter the first date (DD-MM-YYYY): ")
            date_str2 = input("Enter the second date (DD-MM-YYYY): ")

            d1 = validate_date(date_str1)
            d2 = validate_date(date_str2)

            if d1 and d2:
                days = calculate_difference(d1, d2)
                print(f"\nThe difference between {date_str1} and {date_str2} is {days} days.")
            else:
                print("Invalid date format! Please enter the date in DD-MM-YYYY format.")

        elif choice == '2':
            print("Exiting the program. Goodbye!")
            break

        else:
            print("Invalid option. Please choose 1 or 2.")

if __name__ == "__main__":
    main()