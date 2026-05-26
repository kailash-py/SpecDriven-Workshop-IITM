import sys
from datetime import date


def print_header(title):
    width = 60
    print("\n" + "═" * width)
    print(f"║ {title:^{width-4}} ║")
    print("═" * width)


def get_integer_input(prompt, min_val=None, max_val=None):
    while True:
        try:
            value = input(prompt).strip()

            if not value:
                print("❌ Input cannot be empty.")
                continue

            value = int(value)

            if min_val is not None and value < min_val:
                print(f"❌ Value must be at least {min_val}.")
                continue

            if max_val is not None and value > max_val:
                print(f"❌ Value must be at most {max_val}.")
                continue

            return value

        except ValueError:
            print("❌ Please enter a valid number.")


def calculate_exact_age():
    print_header("AGE CALCULATOR")

    current_year = date.today().year

    print("Enter your birth date details:\n")

    year = get_integer_input("📅 Birth Year  : ", 1900, current_year)
    month = get_integer_input("📅 Birth Month : ", 1, 12)

    if month == 2:
        is_leap = (
            (year % 4 == 0 and year % 100 != 0)
            or (year % 400 == 0)
        )
        max_days = 29 if is_leap else 28

    elif month in [4, 6, 9, 11]:
        max_days = 30

    else:
        max_days = 31

    day = get_integer_input(
        f"📅 Birth Day   : ",
        1,
        max_days
    )

    try:
        birth_date = date(year, month, day)

    except ValueError:
        print("\n❌ Invalid date entered.")
        return

    today = date.today()

    if birth_date > today:
        print("\n❌ Birth date cannot be in the future.")
        return

    years = today.year - birth_date.year
    months = today.month - birth_date.month
    days = today.day - birth_date.day

    if days < 0:
        months -= 1

        previous_month = today.month - 1 or 12

        if previous_month == 2:
            days += 28
        elif previous_month in [4, 6, 9, 11]:
            days += 30
        else:
            days += 31

    if months < 0:
        years -= 1
        months += 12

    total_days = (today - birth_date).days

    next_birthday_year = today.year

    if (today.month, today.day) > (month, day):
        next_birthday_year += 1

    try:
        next_birthday = date(
            next_birthday_year,
            month,
            day
        )

    except ValueError:
        next_birthday = date(
            next_birthday_year,
            2,
            28
        )

    days_remaining = (next_birthday - today).days

    print_header("RESULT")

    print(f"🎂 Birth Date        : {birth_date.strftime('%d %B %Y')}")
    print(f"📅 Current Date      : {today.strftime('%d %B %Y')}")

    print("-" * 60)

    print(f"✨ Exact Age         : {years} Years, {months} Months, {days} Days")
    print(f"🗓️ Total Days Lived  : {total_days:,} days")

    if days_remaining == 0:
        print("\n🎉 Happy Birthday! 🎂")

    else:
        print(f"🎈 Next Birthday In : {days_remaining} days")

    print("-" * 60)


def convert_age_units():
    print_header("AGE UNIT CONVERTER")

    age = get_integer_input(
        "👤 Enter your age in years: ",
        0,
        125
    )

    months = age * 12
    days = int(age * 365.25)
    hours = days * 24
    minutes = hours * 60
    seconds = minutes * 60

    print_header("AGE DETAILS")

    print(f"📅 Months   : {months:,}")
    print(f"☀️ Days     : {days:,}")
    print(f"🕒 Hours    : {hours:,}")
    print(f"⏱️ Minutes  : {minutes:,}")
    print(f"⚡ Seconds  : {seconds:,}")

    print("-" * 60)


def calculate_birth_year():
    print_header("BIRTH YEAR ESTIMATOR")

    age = get_integer_input(
        "👤 Enter your current age: ",
        0,
        125
    )

    current_year = date.today().year

    while True:
        answer = input(
            "🎉 Have you celebrated your birthday this year? (y/n): "
        ).strip().lower()

        if answer in ["y", "yes", "n", "no"]:
            break

        print("❌ Please enter y or n.")

    if answer.startswith("y"):
        birth_year = current_year - age
    else:
        birth_year = current_year - age - 1

    print_header("RESULT")

    print(f"🔮 Estimated Birth Year : {birth_year}")

    print("-" * 60)


def main():
    while True:
        print_header("✨ ADVANCED AGE CALCULATOR ✨")

        print("1. Calculate Exact Age")
        print("2. Convert Age Into Units")
        print("3. Estimate Birth Year")
        print("4. Exit")

        print("-" * 60)

        choice = get_integer_input(
            "👉 Select option (1-4): ",
            1,
            4
        )

        if choice == 1:
            calculate_exact_age()

        elif choice == 2:
            convert_age_units()

        elif choice == 3:
            calculate_birth_year()

        elif choice == 4:
            print("\n👋 Thank you for using the app.")
            sys.exit(0)

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()