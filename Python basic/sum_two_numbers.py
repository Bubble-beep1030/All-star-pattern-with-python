#!/usr/bin/env python3

def sum_two_numbers(a, b):
    return a + b
def sum_two_numbers(a, b):
    return a + b

def parse_number(s):
    try:
        return int(s)
    except ValueError:
        try:
            return float(s)
        except ValueError:
            raise ValueError(f"Invalid number: {s!r}")

def main():
    try:
        parts = input("Enter two numbers separated by space: ").strip().split()
        if len(parts) == 2:
            a = parse_number(parts[0])
            b = parse_number(parts[1])
        else:
            a = parse_number(input("Enter first number: ").strip())
            b = parse_number(input("Enter second number: ").strip())
        print(a + b)
    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main()
