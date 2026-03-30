import math


def ordinal(n):
    if 10 <= n % 100 <= 20:
        suffix = "th"
    else:
        suffix = {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return f"{n}{suffix}"


def is_root_or_power_of_two(x, max_n=1000):
    if x <= 0:
        return None

    log2x = math.log2(x)

    # x = 2^(1/n) — x is the nth root of 2
    if log2x > 0:
        n = round(1 / log2x)
        if 1 <= n <= max_n and math.isclose(log2x, 1 / n, rel_tol=1e-9):
            return "root", n

    # x = 2^n — x is 2 raised to the power n
    n = round(log2x)
    if n >= 1 and abs(log2x - n) < 1e-9:
        return "power", n

    return None


def nearest_power_of_two(x):
    if x <= 0:
        return None, None, None
    log2x = math.log2(x)
    n_low = math.floor(log2x)
    n_high = math.ceil(log2x)
    low, high = 2 ** n_low, 2 ** n_high
    if abs(x - low) <= abs(x - high):
        return n_low, low, abs(x - low)
    return n_high, high, abs(x - high)


def main():
    try:
        x = float(input("Enter a number: "))
    except ValueError:
        print("That's not a valid number.")
        return

    if x <= 0:
        print("Please enter a positive number.")
        return

    result = is_root_or_power_of_two(x)

    if result:
        kind, n = result
        if kind == "root":
            print(f"{x} is the {ordinal(n)} root of 2 (2^(1/{n}))")
        else:
            print(f"{x} is 2 to the power of {n} (2^{n})")
    else:
        n, power, remainder = nearest_power_of_two(x)
        print(f"{x} is not a power of 2.")
        print(f"Nearest: 2^{n} = {power} (off by {remainder:.6f})")


main()
