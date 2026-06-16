# master_2.0_demo_branch

A Python repository demonstrating mathematical operations and utilities.

## Overview

This repository contains a comprehensive `math.py` module that provides various mathematical functions including basic arithmetic, advanced calculations, and statistical operations.

## Features

### Basic Arithmetic Operations
- **add(a, b)** - Add two numbers
- **subtract(a, b)** - Subtract b from a
- **multiply(a, b)** - Multiply two numbers
- **divide(a, b)** - Divide a by b (with zero-division protection)

### Advanced Mathematical Operations
- **power(base, exponent)** - Raise base to the power of exponent
- **square_root(n)** - Calculate the square root of a number
- **factorial(n)** - Calculate the factorial of a number
- **absolute(n)** - Get the absolute value of a number
- **round_number(n, decimals)** - Round a number to specified decimal places

### Number Theory Functions
- **is_even(n)** - Check if a number is even
- **is_odd(n)** - Check if a number is odd
- **is_prime(n)** - Check if a number is prime
- **gcd(a, b)** - Calculate the greatest common divisor
- **lcm(a, b)** - Calculate the least common multiple

### Statistical Functions
- **mean(numbers)** - Calculate the arithmetic mean
- **median(numbers)** - Calculate the median value
- **mode(numbers)** - Calculate the mode (most frequent value)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/smit-gandhi-itp/master_2.0_demo_branch.git
cd master_2.0_demo_branch
```

2. No additional dependencies required - uses Python standard library only!

## Usage

### Basic Usage

```python
import math

# Basic arithmetic
result = math.add(5, 3)
print(f"5 + 3 = {result}")  # Output: 5 + 3 = 8

# Advanced operations
result = math.power(2, 10)
print(f"2^10 = {result}")  # Output: 2^10 = 1024

# Check if number is prime
print(math.is_prime(17))  # Output: True

# Statistical operations
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(f"Mean: {math.mean(numbers)}")      # Output: Mean: 5.5
print(f"Median: {math.median(numbers)}")  # Output: Median: 5.5
```

### Running Examples

Run the module directly to see example outputs:

```bash
python math.py
```

## Error Handling

All functions include proper error handling:

```python
import math

# Division by zero
try:
    result = math.divide(10, 0)
except ValueError as e:
    print(e)  # Output: Cannot divide by zero

# Negative square root
try:
    result = math.square_root(-4)
except ValueError as e:
    print(e)  # Output: Cannot calculate square root of negative number

# Empty list for statistical functions
try:
    result = math.mean([])
except ValueError as e:
    print(e)  # Output: Cannot calculate mean of empty list
```

## Requirements

- Python 3.6 or higher
- No external dependencies

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is open source and available for educational purposes.

## Author

Created as a demonstration repository for mathematical operations in Python.
