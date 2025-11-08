#!/usr/bin/env python3
"""
SafeDivision class
"""

class SafeDivision:
    def __enter__(self):
        return self  # Zwracamy sama siebie

    def divide(self, a: float, b: float) -> float:
        return a / b  # Dzielenie liczb

    def __exit__(self, exc_type, exc_value, exc_tb):
        if exc_type is ZeroDivisionError:
            print("Nie mozna dzielic przez zero")
            return True  # Tlumimy wyjatek
        return False  # Inne wyjatki propagujemy