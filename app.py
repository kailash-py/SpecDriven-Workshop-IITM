import sys
from datetime import datetime, date

def print_header(title):
    """Prints a styled header for the CLI."""
    width = 60
    print("\n" + "═" * width)
    print(f"║ {title:^{width-4}} ║")
    print("═" * width)

def get_integer_input(prompt, min_val=None, max_val=None):
    """Safely retrieves integer input within optional boundaries."""
    while True:
        try:
            val = input(prompt).strip()
            if not val:
                print("❌ Error: Input cannot be empty. Please enter a number.")
                continue
            val_int = int(val)
            if min_val is not None and val_int < min_val:
                print(f"❌ Error: Value must be at least {min_val}.")
                continue
            if max_val is not None and val_int > max_val:
                print(f"❌ Error: Value must be at most {max_val}.")
                continue
            return val_int
        except ValueError:
            print("❌ Error: Please enter a valid whole number.")

def calculate_age_from_birthdate():
    """Calculates precision age and birthday countdown based on a birthdate."""
    print_header("CALCULATE AGE FROM BIRTHDATE")
    print("Please enter your birth date details:")
    
    current_year = date.today().year
    birth_year = get_integer_input("📅 Enter Birth Year (e.g., 1995): ", 1900, current_year)
    birth_month = get_integer_input("📅 Enter Birth Month (1-12): ", 1, 12)
    
    # Calculate maximum valid days in this specific month/year
    if birth_month == 2:
        is_leap = (birth_year % 4 == 0 and birth_year % 100 != 0) or (birth_year % 400 == 0)
        max_days = 29 if is_leap else 28
    elif birth_month in [4, 6, 9, 11]:
        max_days = 30
    else:
        max_days = 31
        
    birth_day = get_integer_input(f"📅 Enter Birth Day (1-{max_days}): ", 1, max_days)
    
    try:
        birth_date = date(birth_year, birth_month, birth_day)
    except ValueError as e:
        print(f"\n❌ Error: Invalid date entered ({e}). Please try again.")
        return

    today = date.today()
    if birth_date > today:
        print("\n❌ Error: The birthdate cannot be in the future!")
        return

    # Calculate exact difference in years, months, days
    years = today.year - birth_date.year
    months = today.month - birth_date.month
    days = today.day - birth_date.day

    if days < 0:
        # Borrow days from the previous month
        prev_month = today.month - 1 if today.month > 1 else 12
        prev_year = today.year if today.month > 1 else today.year - 1
        
        if prev_month == 2:
            is_leap = (prev_year % 4 == 0 and prev_year % 100 != 0) or (prev_year % 400 == 0)
            days_in_prev_month = 29 if is_leap else 28
        elif prev_month in [4, 6, 9, 11]:
            days_in_prev_month = 30
        else:
            days_in_prev_month = 31
        
        days += days_in_prev_month
        months -= 1

    if months < 0:
        months += 12
        years -= 1

    # Total days lived
    total_days = (today - birth_date).days

    # Calculate days to next birthday
    next_birthday_year = today.year
    if today > date(today.year, birth_month, birth_day):
        next_birthday_year += 1
    
    # Leap year handling for Feb 29 birthdays
    next_birth_month = birth_month
    next_birth_day = birth_day
    if birth_month == 2 and birth_day == 29:
        is_next_leap = (next_birthday_year % 4 == 0 and next_birthday_year % 100 != 0) or (next_birthday_year % 400 == 0)
        if not is_next_leap:
            # Shift to Feb 28 for non-leap years
            next_birth_day = 28
            
    next_birthday = date(next_birthday_year, next_birth_month, next_birth_day)
    days_to_birthday = (next_birthday - today).days

    print_header("YOUR CALCULATED AGE")
    print(f" 🎂 Birth Date:       {birth_date.strftime('%B %d, %Y')}")
    print(f" 📅 Current Date:     {today.strftime('%B %d, %Y')}")
    print("-" * 60)
    print(f" ✨ Precise Age:      {years} Years, {months} Months, {days} Days")
    print(f" 🗓️  Total Days Lived: {total_days:,} days")
    
    if days_to_birthday == 0:
        print("\n 🎉 🎈 HAPPY BIRTHDAY! Have an amazing and wonderful day! 🎈 🎉")
    else:
        print(f" ⏳ Next Birthday in: {days_to_birthday} days (on {next_birthday.strftime('%A, %B %d, %Y')})")
    print("-" * 60)

def calculate_age_breakdown_from_years():
    """Converts a given age in years into multiple time units."""
    print_header("CONVERT AGE IN YEARS TO DETAILS")
    age_years = get_integer_input("👤 Enter your age in years: ", 0, 125)
    
    # Conversion metrics (accounting for leap years on average)
    months = age_years * 12
    weeks = age_years * 52.1775
    days = age_years * 365.2425
    hours = days * 24
    minutes = hours * 60
    seconds = minutes * 60

    print_header("YOUR CALCULATED AGE DETAILS")
    print(f" Age in Years:        {age_years} years")
    print("-" * 60)
    print(f" 📅 In Months:        ~ {months:,} months")
    print(f" 🗓️  In Weeks:         ~ {int(weeks):,} weeks")
    print(f" ☀️  In Days:          ~ {int(days):,} days")
    print(f" 🕒 In Hours:         ~ {int(hours):,} hours")
    print(f" ⏱️  In Minutes:       ~ {int(minutes):,} minutes")
    print(f" ⚡ In Seconds:       ~ {int(seconds):,} seconds")
    print("-" * 60)
    print(" 💡 Note: Calculations include leap year averages (~365.24 days/yr).")
    print("-" * 60)

def calculate_birth_year_from_age():
    """Estimates the user's birth year based on their current age."""
    print_header("CALCULATE BIRTH YEAR FROM AGE")
    age = get_integer_input("👤 Enter your current age (in years): ", 0, 125)
    
    while True:
        had_birthday = input("🎉 Have you already celebrated your birthday this year? (y/n): ").strip().lower()
        if had_birthday in ['y', 'yes', 'n', 'no']:
            break
        print("❌ Error: Please enter 'y' or 'n'.")

    current_year = date.today().year
    if had_birthday.startswith('y'):
        birth_year = current_year - age
        status_msg = "Already celebrated birthday this year"
    else:
        birth_year = current_year - age - 1
        status_msg = "Not yet celebrated birthday this year"

    print_header("ESTIMATED BIRTH YEAR")
    print(f" Current Age:         {age} years")
    print(f" Current Year:        {current_year}")
    print(f" Status:              {status_msg}")
    print("-" * 60)
    print(f" 🔮 Calculated Birth Year: {birth_year}")
    print("-" * 60)

def main():
    try:
        while True:
            print_header("✨ PREMIUM AGE CALCULATOR SUITE ✨")
            print(" 1. Calculate exact age from Birth Date")
            print(" 2. Convert current Age into months, days, seconds")
            print(" 3. Calculate birth year from current Age")
            print(" 4. Exit")
            print("-" * 60)
            
            choice = get_integer_input("👉 Select an option (1-4): ", 1, 4)
            
            if choice == 1:
                calculate_age_from_birthdate()
            elif choice == 2:
                calculate_age_breakdown_from_years()
            elif choice == 3:
                calculate_birth_year_from_age()
            elif choice == 4:
                print("\n✨ Thank you for using Premium Age Calculator! Goodbye! 👋")
                sys.exit(0)
            
            input("\nPress Enter to return to the main menu...")
    except KeyboardInterrupt:
        print("\n\n👋 Program interrupted. Goodbye!")
        sys.exit(0)

if __name__ == "__main__":
    main()
