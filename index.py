from datetime import datetime

def year_turns_100(name, age):
    current_year = datetime.now().year
    year_100 = current_year + (100 - age)
    print(f"Hello {name}, you will turn 100 years old in the year {year_100}.")

# Run program
name = input("Enter your name: ")
age = int(input("Enter your age: "))
year_turns_100(name, age)
