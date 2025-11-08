#!/usr/bin/env python3
"""
Main file - TESTS EXERCISE II part 1 (4 POINTS)
"""

from logger import Logger
from file_writer import FileWriter
from file_writer2 import FileWriter2
from safe_division import SafeDivision
from pathlib import Path


def main():
    print("CWICZENIE II CZESC 1 - KONTEKST MANAGERY")
    print()

    print("TEST 1: Logger")
    with Logger():
        print("Cos w srodku bloku with")
    print()

    print("TEST 2: FileWriter")
    path = Path("test_file.txt")
    with FileWriter(path) as f:
        f.write("Zapis tekstu do pliku")
    print(f"Plik zapisany: {path.absolute()}")
    print(f"Tresc: {path.read_text()}")
    print()

    print("TEST 3: FileWriter2 (z bledem)")
    path2 = Path("test_file2.txt")
    try:
        with FileWriter2(path2) as f:
            f.write("Zapis przed bledem")
            raise ValueError("Celowy blad!")
    except ValueError:
        print("Wyjatek przechwycony (nie tlumiony)")
    print(f"Plik zapisany mimo bledu: {path2.absolute()}")
    print(f"Tresc: {path.read_text()}")
    print()

    print("TEST 4: SafeDivision")
    with SafeDivision() as sd:
        print(f"10 / 2 = {sd.divide(10, 2)}")
    print("⚠️ Dzielenie przez zero (tlumione):")
    with SafeDivision() as sd:
        sd.divide(10, 0)
    print("Koniec bloku with SafeDivision - program nie przerwany!")
    print()


if __name__ == "__main__":
    main()
