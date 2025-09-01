def base20(num: int) -> str:
    """
    Convert a base-10 integer to base-20 using letters A-T as digits.
    A = 0, B = 1, ..., T = 19
    """
    if num == 0:
        return "A"  # A represents 0
    
    digits = "ABCDEFGHIJKLMNOPQRST"  # 20 symbols
    result = ""
    
    while num > 0:
        remainder = num % 20
        result = digits[remainder] + result
        num //= 20
    
    return result
