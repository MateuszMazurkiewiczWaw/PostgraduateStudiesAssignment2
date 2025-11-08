#!/usr/bin/env python3
"""
Logger class
"""

class Logger:
    def __enter__(self):
        print("Start sekcji logowania")
        return self

    def __exit__(self, exc_type, exc_value, exc_tb):
        print("Koniec sekcji logowania")
        return False  # Nie tlumimy wyjątkow