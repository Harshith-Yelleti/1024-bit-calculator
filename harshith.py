def base20(n: int) -> str:
    """
    Convert a base-10 integer to base-20 string using digits A–T.
    A = 0, B = 1, ..., T = 19
    """
    if n == 0:
        return "A"  # special case
    
    digits = "ABCDEFGHIJKLMNOPQRST"
    result = ""
    
    while n > 0:
        remainder = n % 20
        result = digits[remainder] + result
        n //= 20
    
    return result


def main():
    print("Base-10 to Base-20 Converter (A–T digits)")
    while True:
        try:
            num = int(input("Enter a non-negative integer (or -1 to quit): "))
            if num == -1:
                print("Exiting...")
                break
            if num < 0:
                print("Please enter a non-negative integer.")
                continue
            converted = base20(num)
            print(f"Base-10: {num} → Base-20: {converted}")
        except ValueError:
            print("Invalid input, please enter an integer.")


if __name__ == "__main__":
    main()

