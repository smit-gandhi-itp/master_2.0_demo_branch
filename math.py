"""Math Module

A comprehensive Python module providing various mathematical operations
including basic arithmetic, advanced calculations, and statistical functions.
"""

import math as builtin_math
from typing import List, Union
from functools import reduce
from collections import Counter


def add(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """Add two numbers.
    
    Args:
        a: First number
        b: Second number
        
    Returns:
        Sum of a and b
    """
    return a + b


def subtract(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """Subtract b from a.
    
    Args:
        a: First number
        b: Second number
        
    Returns:
        Difference of a and b
    """
    return a - b


def multiply(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """Multiply two numbers.
    
    Args:
        a: First number
        b: Second number
        
    Returns:
        Product of a and b
    """
    return a * b


def divide(a: Union[int, float], b: Union[int, float]) -> float:
    """Divide a by b.
    
    Args:
        a: Numerator
        b: Denominator
        
    Returns:
        Quotient of a and b
        
    Raises:
        ValueError: If b is zero
    """
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def power(base: Union[int, float], exponent: Union[int, float]) -> Union[int, float]:
    """Raise base to the power of exponent.
    
    Args:
        base: The base number
        exponent: The exponent
        
    Returns:
        base raised to the power of exponent
    """
    return base ** exponent


def square_root(n: Union[int, float]) -> float:
    """Calculate the square root of a number.
    
    Args:
        n: The number
        
    Returns:
        Square root of n
        
    Raises:
        ValueError: If n is negative
    """
    if n < 0:
        raise ValueError("Cannot calculate square root of negative number")
    return builtin_math.sqrt(n)


def factorial(n: int) -> int:
    """Calculate the factorial of a number.
    
    Args:
        n: Non-negative integer
        
    Returns:
        Factorial of n
        
    Raises:
        ValueError: If n is negative or not an integer
    """
    if not isinstance(n, int):
        raise ValueError("Factorial is only defined for integers")
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0 or n == 1:
        return 1
    return builtin_math.factorial(n)


def is_even(n: int) -> bool:
    """Check if a number is even.
    
    Args:
        n: Integer to check
        
    Returns:
        True if n is even, False otherwise
    """
    return n % 2 == 0


def is_odd(n: int) -> bool:
    """Check if a number is odd.
    
    Args:
        n: Integer to check
        
    Returns:
        True if n is odd, False otherwise
    """
    return n % 2 != 0


def is_prime(n: int) -> bool:
    """Check if a number is prime.
    
    Args:
        n: Integer to check
        
    Returns:
        True if n is prime, False otherwise
    """
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(builtin_math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True


def gcd(a: int, b: int) -> int:
    """Calculate the greatest common divisor of two numbers.
    
    Args:
        a: First integer
        b: Second integer
        
    Returns:
        Greatest common divisor of a and b
    """
    return builtin_math.gcd(a, b)


def lcm(a: int, b: int) -> int:
    """Calculate the least common multiple of two numbers.
    
    Args:
        a: First integer
        b: Second integer
        
    Returns:
        Least common multiple of a and b
    """
    return abs(a * b) // gcd(a, b) if a and b else 0


def mean(numbers: List[Union[int, float]]) -> float:
    """Calculate the arithmetic mean of a list of numbers.
    
    Args:
        numbers: List of numbers
        
    Returns:
        Mean of the numbers
        
    Raises:
        ValueError: If the list is empty
    """
    if not numbers:
        raise ValueError("Cannot calculate mean of empty list")
    return sum(numbers) / len(numbers)


def median(numbers: List[Union[int, float]]) -> Union[int, float]:
    """Calculate the median of a list of numbers.
    
    Args:
        numbers: List of numbers
        
    Returns:
        Median of the numbers
        
    Raises:
        ValueError: If the list is empty
    """
    if not numbers:
        raise ValueError("Cannot calculate median of empty list")
    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_numbers[mid - 1] + sorted_numbers[mid]) / 2
    return sorted_numbers[mid]


def mode(numbers: List[Union[int, float]]) -> Union[int, float]:
    """Calculate the mode of a list of numbers.
    
    Args:
        numbers: List of numbers
        
    Returns:
        Mode of the numbers (most frequent value)
        
    Raises:
        ValueError: If the list is empty
    """
    if not numbers:
        raise ValueError("Cannot calculate mode of empty list")
    counter = Counter(numbers)
    max_count = max(counter.values())
    modes = [num for num, count in counter.items() if count == max_count]
    return modes[0]


def absolute(n: Union[int, float]) -> Union[int, float]:
    """Calculate the absolute value of a number.
    
    Args:
        n: The number
        
    Returns:
        Absolute value of n
    """
    return abs(n)


def round_number(n: float, decimals: int = 0) -> float:
    """Round a number to a specified number of decimal places.
    
    Args:
        n: The number to round
        decimals: Number of decimal places (default: 0)
        
    Returns:
        Rounded number
    """
    return round(n, decimals)


if __name__ == "__main__":
    # Example usage
    print("Math Module Examples:")
    print(f"Add: 5 + 3 = {add(5, 3)}")
    print(f"Subtract: 10 - 4 = {subtract(10, 4)}")
    print(f"Multiply: 6 * 7 = {multiply(6, 7)}")
    print(f"Divide: 20 / 4 = {divide(20, 4)}")
    print(f"Power: 2^8 = {power(2, 8)}")
    print(f"Square root: √16 = {square_root(16)}")
    print(f"Factorial: 5! = {factorial(5)}")
    print(f"Is 7 prime? {is_prime(7)}")
    print(f"GCD of 48 and 18: {gcd(48, 18)}")
    print(f"LCM of 12 and 15: {lcm(12, 15)}")
    print(f"Mean of [1, 2, 3, 4, 5]: {mean([1, 2, 3, 4, 5])}")
    print(f"Median of [1, 2, 3, 4, 5]: {median([1, 2, 3, 4, 5])}")
