from datetime import datetime
from dateutil.relativedelta import relativedelta


def get_birth_date():
    """Prompt the user to enter their date of birth."""
    while True:
        dob = input("Enter your date of birth (DD/MM/YYYY): ")

        try:
            return datetime.strptime(dob, "%d/%m/%Y")
        except ValueError:
            print("❌ Invalid date. Please use the format DD/MM/YYYY.\n")


def get_age(birth_date):
    """Return the age as years, months, and days."""
    today = datetime.now()
    age = relativedelta(today, birth_date)

    return age.years, age.months, age.days


def display_age(years, months, days):
    print(f"\n🎉 You are {years} years, {months} months, and {days} days old.")


def main():
    birth_date = get_birth_date()
    years, months, days = get_age(birth_date)
    display_age(years, months, days)


if __name__ == "__main__":
    main()
