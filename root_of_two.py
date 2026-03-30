import math


def is_root_of_two(x):
    # x is an nth root of 2 if x^n = 2, so n = log(2) / log(x)
    if x <= 0 or x == 1:
        return None
    n = math.log(2) / math.log(x)
    rounded = round(n)
    if rounded >= 1 and abs(n - rounded) < 1e-9:
        return rounded
    return None


def ordinal(n):
    if n == 1:
        return "1st"
    elif n == 2:
        return "2nd"
    elif n == 3:
        return "3rd"
    else:
        return f"{n}th"


def main():
    try:
        x = float(input("Enter a number: "))
    except ValueError:
        print("That's not a valid number.")
        return

    n = is_root_of_two(x)
    if n is not None:
        print(f"{x} is the {ordinal(n)} root of 2.")
    else:
        print(f"{x} is not a root of 2.")


main()
