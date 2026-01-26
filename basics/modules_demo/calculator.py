# Calculator.py
# A simple calculator module demostrating basic arithmetic operations.
# Created: 26 January 2026
def add(a, b):
    """Add two numbers."""
    return a + b

def subtract(a, b):
    """Subtract b from a."""
    return a - b

def multiply(a, b):
    """Multiply two numbers."""
    return a * b

def divide(a, b):
    """Divide a by b."""
    if b== 0:
        return "Error: Cannot divide by zero!"
    return a / b

def power(base, exponent):
    """Calculate base raised to exponent."""
    return base ** exponent

def percentage(value, percent):
    """Calculate percentage of a value"""
    return (value * percent) / 100

# Tese the module when run directly
if __name__ == "__main__":
    print("🧮 Calculator Module Test")
    print("=" * 40)
    print(f"10 + 5 = {add(10, 5)}")
    print(f"10 - 5 = {subtract(10, 5)}")
    print(f"10 * 5 = {multiply(10, 5)}")
    print(f"10 / 5 = {divide(10 , 5)}")
    print(f"2 ^ 3 = {power(2, 3)}")
    print(f"20% of 150 = {percentage(150, 20)}")