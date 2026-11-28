
def clean_pan(pan):
    """
    Removes spaces from a PAN and converts it to uppercase.
    """
    if not isinstance(pan, str):
        raise ValueError("PAN must be a string.")

    pan = pan.strip()

    if not pan:
        raise ValueError("PAN cannot be empty.")

    return pan.replace(" ", "").upper()


def parse_amount(text):
    """
    Converts an amount such as 'Rs 12,50,000' into an integer.
    """
    if not isinstance(text, str):
        raise ValueError("Amount must be a string.")

    text = text.replace("Rs", "").replace(",", "").strip()

    if not text or not text.isdigit():
        raise ValueError("Invalid amount.")

    return int(text)


def parse_tax_slab(line):
    """
    Parses LOW-HIGH:RATE into a tuple.
    """
    if not isinstance(line, str):
        raise ValueError("Tax slab must be a string.")

    try:
        limits, rate = line.split(":")
        low, high = limits.split("-")

        low = int(low.strip())
        high = int(high.strip())
        rate = int(rate.strip())

    except (ValueError, AttributeError):
        raise ValueError("Invalid tax slab format.")

    if low < 0 or high < low or rate < 0:
        raise ValueError("Invalid tax slab values.")

    return low, high, rate


def main():
    print("==== Running clean_pan ====")
    value = input("Enter a PAN (e.g. abcde 1234f): ")

    try:
        print("Cleaned PAN:", clean_pan(value))
    except ValueError as error:
        print("Invalid PAN:", error)

    print("\n==== Running parse_amount ====")
    value = input("Enter an amount (e.g. Rs 12,50,000): ")

    try:
        print("Amount in rupees:", parse_amount(value))
    except ValueError as error:
        print("Invalid amount:", error)

    print("\n==== Running parse_tax_slab ====")
    value = input("Enter a tax slab (e.g. 250000-500000:5): ")

    try:
        print("Tax slab (low, high, rate):", parse_tax_slab(value))
    except ValueError as error:
        print("Invalid tax slab:", error)


if __name__ == "__main__":
    main()
